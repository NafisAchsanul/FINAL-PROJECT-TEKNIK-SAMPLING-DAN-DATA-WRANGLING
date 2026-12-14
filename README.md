# Final Project — Data Wrangling | ITS (Spotify Genre Data)

**Course:** Teknik Sampling dan Data Wrangling  
**Department:** Department of Statistics, Institut Teknologi Sepuluh Nopember (ITS)  

## Group Members
1. **Rayhan Naafi' Firdausa Muhammad** - 5052251039
2. **Nafis Achsanul Wafi** - 5052251045

## Project Objectives
Proyek ini mendokumentasikan alur pengolahan Spotify Genre dataset secara menyeluruh, meliputi pemahaman data, penilaian kualitas data, pembersihan dan transformasi, validasi otomatis, eksekusi yang dapat direproduksi, serta analisis eksploratif deskriptif.

## Dataset and Observation Unit
Dataset Spotify Genre Dataset (`spotify_songs.csv`) memuat informasi metadata dan karakteristik audio dari lagu-lagu yang dikurasi dalam berbagai playlist di platform Spotify.

- Dimensi Mentah: `32.833` baris dan `23` kolom.
- Unit Observasi: Kemunculan satu lagu di dalam sebuah playlist (playlist–track appearance).
- Identitas Entitas: Terdapat `28.356` lagu unik (`track_id`), `22.545` album unik (`track_album_id`), dan `471` playlist unik (`playlist_id`) yang terbagi ke dalam `6` genre utama (`edm`, `latin`, `pop`, `r&b`, `rap`, `rock`) dan `24` sub-genre.

Source: Spotify Genre dataset provided through the official course repository:
https://github.com/neni1705/FinalProject_DataWrangling-DS-ITS

### Analytical Question
1. Bagaimana `energy`, `danceability`, `valence`, `acousticness`, `speechiness` berbeda antar `playlist_genre`?
Genre Pop menempati rata-rata popularitas tertinggi sekaligus memiliki danceability dan valence yang tinggi, sedangkan EDM mendominasi pada aspek energy dan loudness namun memiliki median popularitas yang lebih rendah akibat banyaknya trek instrumental/klub niche. Sebaliknya, Rap menonjol dengan nilai speechiness tertinggi jauh melampaui lima genre lainnya.

2. Seberapa kuat fitur audio berasosiasi dengan `track_popularity`, dan apakah kesimpulannya berubah oleh keputusan preprocessing?
Terlihat bukti kuat, fenomena yang terjadi pada industri musik modern, di mana rata-rata loudness meningkat tajam dari era 1970an/1980-an menuju puncak kekerasannya pada era 2010an–2020an. Seiring dengan meningkatnya era streaming, rata-rata durasi lagu (duration_min) juga mengalami penyusutan signifikan pada dekade 2010s–2020s dibandingkan era 1980s–1990s.

3. Bagaimana `energy` berubah menurut dekade rilis pada tiap genre?
Lagu-lagu yang masuk ke lebih dari satu kategori genre (multi genre) menunjukkan distribusi skor popularitas yang lebih tinggi dibandingkan lagu Single-Genre, mengindikasikan bahwa daya tarik crossover antar playlist berkorelasi positif dengan eksposur pendengar di Spotify.

<img width="1584" height="1084" alt="image" src="https://github.com/user-attachments/assets/8e38738f-b4c8-4207-9f72-cd36e47ff533" />

## Repository Structure
```
FINAL-PROJECT-TEKNIK-SAMPLING-DAN-DATA-WRANGLING/
├── data/
│   ├── raw/
│   │   └── spotify_songs.csv
│   ├── interim/
│   │   └── spotify_songs_clean.csv
│   └── processed/
│       ├── spotify_songs_final.csv
│       └── spotify_songs_integrated.csv
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_quality_assessment.ipynb
│   ├── 03_cleaning_transformation.ipynb
│   ├── 04_validation_eda.ipynb
│   └── 05_kaggle_publication.ipynb
├── src/
│   ├── __init__.py
│   ├── cleaning.py
│   ├── transformation.py
│   └── validation.py
├── reports/
│   ├── data_dictionary.csv
│   ├── quality_issue_log.csv
│   ├── quality_comparison.csv
│   ├── validation_result.csv
│   └── final_report.md
├── figures/
├── requirements.txt
├── README.md
└── .gitignore
```

## Anggota Kelompok

| Nama | NRP | Kontribusi |
| :--- | :---: | :--- |
| Rayhan Naafi' Firdausa Muhammad | 5052251039 | Task A, Task C (quality assessment, issue log, indikator kualitas), Task D, Task E (EDA dan interpretasi), Task F, GitHub repository dan Kaggle Notebook |
| Nafis Achsanul Wafi | 5052251045 | Task A, Task B, Presentation slides, Repository file upload |

## Deliverables & Publication Links
Kaggle Notebook: https://www.kaggle.com/code/rayhannaafi/final-project-tsdw
