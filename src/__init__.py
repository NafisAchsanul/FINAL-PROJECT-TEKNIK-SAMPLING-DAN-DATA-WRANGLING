"""
Paket `src` untuk Final Project Teknik Sampling dan Data Wrangling (ITS).
Struktur modul:
- cleaning.py       : Pembersihan data mentah (listwise deletion, kanonisasi artis, deduplikasi multi-genre).
- transformation.py : Feature engineering, transformasi distribusi (log1p, Z-score), dan pengayaan fitur.
- validation.py     : Pengujian otomatis integritas data dan komparasi metrik kualitas sebelum vs sesudah wrangling.

Repositori: https://github.com/NafisAchsanul/FINAL-PROJECT-TEKNIK-SAMPLING-DAN-DATA-WRANGLING
"""

from .cleaning import clean_spotify_data
from .transformation import transform_and_enrich_data
from .validation import validate_processed_data, build_quality_comparison

__all__ = [
    "clean_spotify_data",
    "transform_and_enrich_data",
    "validate_processed_data",
    "build_quality_comparison",
]
