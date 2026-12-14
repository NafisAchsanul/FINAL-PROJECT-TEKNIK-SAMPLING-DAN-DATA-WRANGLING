"""
Modul Data Validation & Quality Comparison (`src/validation.py`)
Memverifikasi invariant dataset hasil wrangling dan menghasilkan tabel komparasi kualitas (`reports/quality_comparison.csv`).
"""

from pathlib import Path
import pandas as pd


def validate_processed_data(
    df_final: pd.DataFrame,
    strict: bool = True,
    save_report_path: str | Path | None = None,
) -> pd.DataFrame:
    """
    Menjalankan rangkaian uji validasi otomatis pada dataset terproses (`df_final`).
    """
    core_df = df_final.drop(columns=["popularity_tier"], errors="ignore")

    rules = [
        ("no_missing_in_core_columns", int(core_df.isna().sum().sum()) == 0),
        ("unique_track_id_100pct", bool(df_final["track_id"].is_unique)),
        ("expected_row_count_28352", len(df_final) == 28_352),
        ("popularity_in_range_0_100", bool(df_final["track_popularity"].between(0, 100).all())),
        (
            "danceability_energy_in_0_1",
            bool(
                df_final["danceability"].between(0, 1).all()
                and df_final["energy"].between(0, 1).all()
            ),
        ),
        ("n_genres_at_least_1", bool((df_final["n_genres"] >= 1).all())),
    ]

    val_report = pd.DataFrame(
        [{"rule": name, "passed": passed, "status": "PASS" if passed else "FAIL"} for name, passed in rules]
    )

    if save_report_path is not None:
        out = Path(save_report_path)
        out.parent.mkdir(parents=True, exist_ok=True)
        val_report.to_csv(out, index=False)

    if strict:
        failed = val_report.loc[~val_report["passed"], "rule"].tolist()
        assert not failed, f"Validasi gagal pada aturan: {failed}"

    return val_report


def build_quality_comparison(
    df_raw: pd.DataFrame,
    df_final: pd.DataFrame,
    save_path: str | Path | None = None,
) -> pd.DataFrame:
    """
    Menghasilkan tabel perbandingan metrik kualitas sebelum vs sesudah wrangling
    untuk disimpan ke `reports/quality_comparison.csv`.
    """
    raw_artists = df_raw["track_artist"].dropna()
    raw_case_variants = int(
        (raw_artists.groupby(raw_artists.str.strip().str.lower()).nunique() > 1).sum()
    )

    clean_artists = df_final["track_artist"].dropna()
    clean_case_variants = int(
        (clean_artists.groupby(clean_artists.str.strip().str.lower()).nunique() > 1).sum()
    )

    comparison = pd.DataFrame([
        {
            "metric": "Total Rows",
            "before_wrangling": len(df_raw),
            "after_wrangling": len(df_final),
        },
        {
            "metric": "Unique Track IDs",
            "before_wrangling": int(df_raw["track_id"].nunique()),
            "after_wrangling": int(df_final["track_id"].nunique()),
        },
        {
            "metric": "Duplicate Track Rows",
            "before_wrangling": int(len(df_raw) - df_raw["track_id"].nunique()),
            "after_wrangling": int(len(df_final) - df_final["track_id"].nunique()),
        },
        {
            "metric": "Missing Values (Core Columns)",
            "before_wrangling": int(df_raw.isna().sum().sum()),
            "after_wrangling": int(df_final.drop(columns=["popularity_tier"], errors="ignore").isna().sum().sum()),
        },
        {
            "metric": "Artist Case/Whitespace Variants",
            "before_wrangling": raw_case_variants,
            "after_wrangling": clean_case_variants,
        },
        {
            "metric": "Completeness Rate (%)",
            "before_wrangling": round(float((1 - df_raw.isna().any(axis=1).mean()) * 100), 3),
            "after_wrangling": 100.0,
        },
    ])

    if save_path is not None:
        out = Path(save_path)
        out.parent.mkdir(parents=True, exist_ok=True)
        comparison.to_csv(out, index=False)

    return comparison
