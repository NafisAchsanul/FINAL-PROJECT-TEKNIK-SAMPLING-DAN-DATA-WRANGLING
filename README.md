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

## Workflow
<img width="11940" height="4140" alt="data_wrangling_workflow" src="https://github.com/user-attachments/assets/3a65cb42-b445-424d-85de-331b68a29b67" />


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

### Analytical Question
1. Bagaimana `energy`, `danceability`, `valence`, `acousticness`, `speechiness` berbeda antar `playlist_genre`?
Genre Pop menempati rata-rata popularitas tertinggi sekaligus memiliki danceability dan valence yang tinggi, sedangkan EDM mendominasi pada aspek energy dan loudness namun memiliki median popularitas yang lebih rendah akibat banyaknya trek instrumental/klub niche. Sebaliknya, Rap menonjol dengan nilai speechiness tertinggi jauh melampaui lima genre lainnya.

2. Seberapa kuat fitur audio berasosiasi dengan `track_popularity`, dan apakah kesimpulannya berubah oleh keputusan preprocessing?
Terlihat bukti kuat, fenomena yang terjadi pada industri musik modern, di mana rata-rata loudness meningkat tajam dari era 1970an/1980-an menuju puncak kekerasannya pada era 2010an–2020an. Seiring dengan meningkatnya era streaming, rata-rata durasi lagu (duration_min) juga mengalami penyusutan signifikan pada dekade 2010s–2020s dibandingkan era 1980s–1990s.

3. Bagaimana `energy` berubah menurut dekade rilis pada tiap genre?
Lagu-lagu yang masuk ke lebih dari satu kategori genre (multi genre) menunjukkan distribusi skor popularitas yang lebih tinggi dibandingkan lagu Single-Genre, mengindikasikan bahwa daya tarik crossover antar playlist berkorelasi positif dengan eksposur pendengar di Spotify.

<img width="1584" height="1084" alt="image" src="https://github.com/user-attachments/assets/8e38738f-b4c8-4207-9f72-cd36e47ff533" />

## Member Contribution

| Nama | NRP | Kontribusi |
| :--- | :---: | :--- |
| Rayhan Naafi' Firdausa Muhammad | 5052251039 | Task A, Task C, Task D, Task E, Task F, GitHub repository dan Kaggle Notebook |
| Nafis Achsanul Wafi | 5052251045 | Task A, Task B, Task C, Presentation slides, Repository file upload |

## Reproducibility (Cara Menjalankan Ulang Proyek)

Seluruh alur *data wrangling*, validasi otomatis, dan analisis eksploratif (EDA) pada proyek ini dirancang agar dapat dijalankan ulang secara deterministik (`random_state=42` / `np.random.seed(42)`), baik di lingkungan lokal maupun di **Kaggle Notebook**.

### Opsi 1: Menjalankan Secara Lokal (VS Code / Jupyter / Terminal)

1. **Clone Repositori**
   ```bash
   git clone [https://github.com/NafisAchsanul/FINAL-PROJECT-TEKNIK-SAMPLING-DAN-DATA-WRANGLING.git](https://github.com/NafisAchsanul/FINAL-PROJECT-TEKNIK-SAMPLING-DAN-DATA-WRANGLING.git)
   cd FINAL-PROJECT-TEKNIK-SAMPLING-DAN-DATA-WRANGLING
   ```

2. **Buat Virtual Environment & Instal Dependensi**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS / Linux:
   source .venv/bin/activate

   pip install -r requirements.txt
   ```

3. **Pastikan Dataset Mentah Tersedia**
   Pastikan file `spotify_songs.csv` berada pada jalur `data/raw/spotify_songs.csv`.

4. **Jalankan Notebook Secara Berurutan atau Eksekusi Pipeline Modular (`src/`)**
   - **Melalui Jupyter Notebook (`notebooks/`):** Jalankan berurutan mulai dari `01_data_understanding.ipynb` hingga `04_validation_eda.ipynb`.
   - **Melalui Modul Python (`src/`):** Jalankan perintah berikut dari *root* direktori proyek untuk memproduksi ulang seluruh dataset terproses dan laporan validasi secara otomatis:
     ```bash
     python -c "import pandas as pd; from src.cleaning import clean_spotify_data; from src.transformation import transform_and_enrich_data; from src.validation import validate_processed_data, build_quality_comparison; df_raw = pd.read_csv('data/raw/spotify_songs.csv'); df_clean = clean_spotify_data(df_raw, save_path='data/interim/spotify_songs_clean.csv'); df_final = transform_and_enrich_data(df_clean, save_path='data/processed/spotify_songs_final.csv'); validate_processed_data(df_final, save_report_path='reports/validation_result.csv'); build_quality_comparison(df_raw, df_final, save_path='reports/quality_comparison.csv'); print('Pipeline selesai dan seluruh validasi PASS.')"
     ```

---

### Opsi 2: Menjalankan di Kaggle Notebook (Tanpa Instalasi Lokal)

1. Buka publikasi notebook di Kaggle: **[Final-Project-TSDW](https://www.kaggle.com/code/rayhannaafi/final-project-tsdw)**.
2. Klik tombol **Copy & Edit** di pojok kanan atas untuk menyalin notebook beserta input dataset **Spotify Songs** ke akun Kaggle Anda.
3. Klik **Run All** pada toolbar editor; seluruh artefak keluaran (`spotify_songs_clean.csv`, `spotify_songs_final.csv`, `validation_results.csv`, `quality_comparison.csv`, dan grafik PNG) akan otomatis dihasilkan pada direktori `/kaggle/working/`.

## Deliverables & Publication Links
Github Repository: https://github.com/NafisAchsanul/FINAL-PROJECT-TEKNIK-SAMPLING-DAN-DATA-WRANGLING

Kaggle Notebook: https://www.kaggle.com/code/rayhannaafi/final-project-tsdw

Presentation Slides: https://www.canva.com/design/DAHcWvq2F_g/db0Epl2XvEhzXiIfkfwY4w/edit

Video Presentasi: https://youtu.be/VQ1HnpyTGcw

## Penggunaan AI yang Bertanggung Jawab (Responsible Use of AI)
Perangkat berbasis AI digunakan untuk membantu penyusunan draf kode (*code drafting*), penelusuran galat (*debugging*), penstrukturan modul, serta penyusunan dokumentasi laporan dan README. Seluruh anggota kelompok telah meninjau, menjalankan ulang, dan memverifikasi setiap baris kode maupun interpretasi analisis yang diserahkan. Seluruh keputusan terkait kualitas data dan temuan yang dilaporkan telah diperiksa kembali terhadap dataset sumber serta keluaran (*output*) yang dihasilkan oleh kedua anggota kelompok.

## Keterbatasan Analisis (Limitations)
- Label *playlist* (`playlist_genre` dan `playlist_subgenre`) tidak merepresentasikan label genre *ground-truth* yang independen untuk setiap lagu, melainkan mencerminkan kurasi daftar putar tempat lagu tersebut dihimpun.
- Penyaringan atau pemisahan konteks *playlist* yang ambigu dapat mengurangi cakupan data (*coverage*) dan memengaruhi ringkasan statistik di tingkat genre.
- Nilai pengganti seperti `Unknown` merupakan penanda transparan (*placeholder*) untuk metadata yang hilang, bukan nilai kebenaran asli yang berhasil dipulihkan.
- Penanda pencilan (*outlier flags*) bersifat diagnostik untuk menandai observasi ekstrem dan tidak membuktikan bahwa data tersebut merupakan kesalahan pencatatan.
- Skor popularitas Spotify (`track_popularity`) bersifat dinamis dan dapat berubah seiring waktu; hasil analisis ini hanya menggambarkan kondisi pada cuplikan (*snapshot*) dataset yang digunakan.
- Analisis yang dilakukan bersifat deskriptif-eksploratif dan tidak dimaksudkan untuk membuktikan hubungan sebab-akibat (*kausalitas*).
