"""
Modul Data Cleaning (`src/cleaning.py`)
Menangani isu kualitas data dari `spotify_songs.csv` (data/raw/) menjadi dataset bersih (data/interim/ atau data/processed/).
"""

from pathlib import Path
import numpy as np
import pandas as pd


def clean_spotify_data(
    df_raw: pd.DataFrame,
    save_path: str | Path | None = None,
) -> pd.DataFrame:
    """
    Membersihkan dataset mentah Spotify Genre Songs (`n = 32.833` -> `n = 28.352` lagu unik):
    1. Listwise deletion pada baris dengan metadata identitas kosong (`track_name`, `track_artist`, `track_album_name`).
    2. Pemangkasan whitespace berlebih serta kanonisasi kapitalisasi nama artis berbasis modus.
    3. Agregasi keanggotaan multi-genre & playlist sebelum deduplikasi berbasis `track_id`.
    4. Pembuatan indikator kualitas data (`is_zero_tempo`, `is_extreme_duration`, `is_zero_popularity`).
    """
    # 1. Listwise deletion (5 baris kosong)
    df_step1 = df_raw.dropna(subset=["track_name", "track_artist", "track_album_name"]).copy()

    # 2. Standardisasi whitespace & kanonisasi nama artis
    text_cols = [
        "track_name",
        "track_artist",
        "track_album_name",
        "playlist_genre",
        "playlist_subgenre",
    ]
    for col in text_cols:
        df_step1[col] = df_step1[col].astype(str).str.strip()

    df_step1["artist_key"] = df_step1["track_artist"].str.lower()
    canonical_artist = (
        df_step1.groupby("artist_key")["track_artist"]
        .agg(lambda s: s.mode().iloc[0])
    )
    df_step1["track_artist"] = df_step1["artist_key"].map(canonical_artist)
    df_step1.drop(columns=["artist_key"], inplace=True)

    # 3. Agregasi multi-genre & multi-playlist sebelum deduplikasi
    genre_agg = (
        df_step1.groupby("track_id", as_index=False)
        .agg(
            genre_all=("playlist_genre", lambda s: "|".join(sorted(s.unique()))),
            subgenre_all=("playlist_subgenre", lambda s: "|".join(sorted(s.unique()))),
            n_genres=("playlist_genre", "nunique"),
            n_playlists=("playlist_id", "nunique"),
        )
    )

    df_clean = (
        df_step1.sort_values(["track_popularity", "playlist_id"], ascending=[False, True])
        .drop_duplicates(subset=["track_id"], keep="first")
        .merge(genre_agg, on="track_id", how="left")
    )

    df_clean["genre_scope"] = np.where(
        df_clean["n_genres"] >= 2,
        "Multi-Genre (≥2 Genre)",
        "Single-Genre (1 Genre)",
    )

    # 4. Flagging anomali domain tanpa menghapus observasi valid
    df_clean["is_zero_tempo"] = (df_clean["tempo"] == 0).astype(int)
    df_clean["is_extreme_duration"] = (
        (df_clean["duration_ms"] < 30_000) | (df_clean["duration_ms"] > 600_000)
    ).astype(int)
    df_clean["is_zero_popularity"] = (df_clean["track_popularity"] == 0).astype(int)

    if save_path is not None:
        out = Path(save_path)
        out.parent.mkdir(parents=True, exist_ok=True)
        df_clean.to_csv(out, index=False)

    return df_clean
