"""
Modul Data Transformation & Feature Enrichment (`src/transformation.py`)
Mengubah dataset bersih menjadi dataset siap-analisis (`data/processed/spotify_songs_final.csv`).
"""

from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler


def transform_and_enrich_data(
    df_clean: pd.DataFrame,
    save_path: str | Path | None = None,
) -> pd.DataFrame:
    """
    Melakukan ekstraksi fitur temporal, transformasi distribusi, scaling, dan pengayaan fitur:
    1. Ekstraksi `date_precision`, `release_year`, dan `release_decade` dari `track_album_release_date`.
    2. Konversi durasi ke menit (`duration_min`), segmentasi `popularity_tier`, dan `mood_index`.
    3. Transformasi `log1p` untuk fitur miring ekstrem (`instrumentalness`, `speechiness`, `liveness`).
    4. Standardisasi Z-score (`StandardScaler`) untuk fitur audio utama.
    5. Pengayaan fitur agregat konteks genre dan produktivitas artis.
    """
    df_final = df_clean.copy()

    # 1. Ekstraksi fitur temporal & presisi tanggal rilis
    date_str = df_final["track_album_release_date"].astype(str)
    df_final["date_precision"] = np.select(
        [date_str.str.len() == 10, date_str.str.len() == 7, date_str.str.len() == 4],
        ["YYYY-MM-DD", "YYYY-MM", "YYYY"],
        default="Other",
    )
    df_final["release_year"] = pd.to_numeric(
        date_str.str.slice(0, 4), errors="coerce"
    ).astype("Int64")
    df_final["release_decade"] = ((df_final["release_year"] // 10) * 10).astype(str) + "s"

    # 2. Feature engineering turunan
    df_final["duration_min"] = (df_final["duration_ms"] / 60_000.0).round(4)
    df_final["popularity_tier"] = pd.cut(
        df_final["track_popularity"],
        bins=[-1, 25, 50, 75, 100],
        labels=["Low (0-25)", "Medium (26-50)", "High (51-75)", "Very High (76-100)"],
    )
    df_final["mood_index"] = ((df_final["valence"] + df_final["energy"]) / 2.0).round(4)

    # 3. Transformasi log1p pada fitur skewed
    for skew_col in ["instrumentalness", "speechiness", "liveness"]:
        df_final[f"{skew_col}_log1p"] = np.log1p(df_final[skew_col].clip(lower=0))

    # 4. Standardisasi Z-score pada fitur audio utama
    scale_cols = [
        "danceability",
        "energy",
        "loudness",
        "speechiness",
        "acousticness",
        "valence",
        "tempo",
        "duration_min",
    ]
    scaler = StandardScaler()
    scaled_values = scaler.fit_transform(df_final[scale_cols])
    for idx, col in enumerate(scale_cols):
        df_final[f"{col}_z"] = scaled_values[:, idx]

    # 5. Pengayaan fitur agregat konteks genre & artis
    df_final["genre_avg_popularity"] = (
        df_final.groupby("playlist_genre")["track_popularity"].transform("mean").round(2)
    )
    df_final["popularity_vs_genre"] = (
        df_final["track_popularity"] - df_final["genre_avg_popularity"]
    ).round(2)
    df_final["artist_track_count"] = (
        df_final.groupby("track_artist")["track_id"].transform("count")
    )

    if save_path is not None:
        out = Path(save_path)
        out.parent.mkdir(parents=True, exist_ok=True)
        df_final.to_csv(out, index=False)

    return df_final
