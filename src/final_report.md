# Laporan Akhir Proyek: End-to-End Data Wrangling & Exploratory Data Analysis pada Dataset Spotify Genre Songs

- **Mata Kuliah:** Teknik Sampling dan Data Wrangling  
- **Kelompok:** NRP 016 (Rayhan Naafi) & NRP 032 (Nafis Achsanul)  
- **Dataset Sumber:** Spotify Genre Songs (`spotify_songs.csv` — TidyTuesday / Spotify API)  
- **Repositori GitHub:** [FINAL-PROJECT-TEKNIK-SAMPLING-DAN-DATA-WRANGLING](https://github.com/NafisAchsanul/FINAL-PROJECT-TEKNIK-SAMPLING-DAN-DATA-WRANGLING)  
- **Publikasi Kaggle:** [Final-Project-TSDW](https://www.kaggle.com/code/rayhannaafi/final-project-tsdw)  

---

## 1. Ringkasan Eksekutif & Pertanyaan Analitis

Dataset mentah `spotify_songs.csv` menghimpun **32.833 observasi** entri lagu yang tersebar pada berbagai *playlist* Spotify lintas 6 genre utama (`edm`, `rap`, `pop`, `r&b`, `latin`, `rock`) beserta 12 fitur audio kuantitatif dan metadata rilis. Sebelum dapat digunakan untuk analisis statistik yang sahih, dataset ini mengandung sejumlah tantangan struktural—terutama duplikasi berbasis keanggotaan *playlist*, ketidakseragaman format tanggal rilis, variasi penulisan nama artis, serta kemiringan (*skewness*) ekstrem pada beberapa fitur akustik.

Melalui alur *data wrangling* yang terstruktur dan tervalidasi secara otomatis, dataset berhasil dikonsolidasikan menjadi **28.352 lagu unik** (`track_id` 100% unik, tingkat kelengkapan kolom inti 100%) untuk menjawab tiga pertanyaan analitis utama:

1. **AQ1 (Profil Audio & Popularitas Lintas Genre):** Bagaimana perbedaan karakteristik fitur audio utama (*danceability*, *energy*, *valence*, *tempo*, *acousticness*) dan distribusi skor popularitas di antara enam genre utama Spotify?
2. **AQ2 (Evolusi Karakteristik Musik Lintas Dekade):** Bagaimana pergeseran profil akustik dan dinamika kekuatan suara (*loudness* dan durasi lagu) pada katalog musik dari dekade 1970-an hingga 2020-an?
3. **AQ3 (Dampak Cakupan Multi-Genre terhadap Popularitas):** Apakah lagu yang terkurasi pada lebih dari satu genre (*Multi-Genre*, $\ge 2$ genre) memiliki tingkat popularitas yang lebih tinggi dibandingkan lagu yang hanya muncul pada satu genre (*Single-Genre*)?

---

## 2. Task A — Data Gathering & Understanding

- **Dimensi Awal:** $32.833 \text{ baris} \times 23 \text{ kolom}$.
- **Klasifikasi Skema Kolom:**
  - **Identitas & Metadata Lagu (4 kolom):** `track_id`, `track_name`, `track_artist`, `track_popularity` ($0\text{--}100$).
  - **Metadata Album & Rilis (3 kolom):** `track_album_id`, `track_album_name`, `track_album_release_date`.
  - **Konteks Kurasi Playlist (4 kolom):** `playlist_name`, `playlist_id`, `playlist_genre` (6 kategori), `playlist_subgenre` (24 subgenre).
  - **Fitur Audio Spotify (12 kolom):** `danceability`, `energy`, `key`, `loudness`, `mode`, `speechiness`, `acousticness`, `instrumentalness`, `liveness`, `valence`, `tempo`, `duration_ms`.
- **Dokumentasi Kamus Data:** Seluruh definisi tipe data, kardinalitas unik, rentang nilai, dan deskripsi domain telah didokumentasikan pada `reports/data_dictionary.csv`.

---

## 3. Task B — Data Quality Assessment (4 Dimensi)

Evaluasi menyeluruh terhadap empat dimensi kualitas data mengidentifikasi sejumlah isu utama yang dicatat pada `reports/quality_issue_log.csv`:

| Dimensi Kualitas | Temuan Utama pada Data Mentah ($n = 32.833$) | Dampak Analitis jika Tidak Ditangani |
| :--- | :--- | :--- |
| **1. Completeness** | Terdapat **5 baris** ($0{,}015\%$) dengan nilai kosong (*missing*) simultan pada `track_name`, `track_artist`, dan `track_album_name`. Seluruh fitur audio numerik lengkap ($0$ *missing*). | Berisiko menimbulkan kegagalan pada pengelompokan metadata teks dan penghitungan produktivitas artis. |
| **2. Uniqueness & Integrity** | Hanya terdapat **28.352 `track_id` unik**; sebanyak **4.481 baris ($13{,}65\%$)** merupakan kemunculan ulang lagu yang sama di *playlist* berbeda. Ditemukan pula `playlist_id` dengan lebih dari satu nama/genre. | Menyebabkan *overcounting* dan bias bobot pada statistik deskriptif tingkat lagu apabila dianalisis tanpa deduplikasi. |
| **3. Consistency** | Format `track_album_release_date` tercampur antara `YYYY-MM-DD`, `YYYY-MM`, dan `YYYY` (dengan artefak tanggal default `-01-01`). Ditemukan variasi spasi berlebih dan perbedaan kapitalisasi pada penulisan `track_artist`. | Menggagalkan konversi tipe `datetime` standar dan memecah agregasi artis yang sama menjadi beberapa entitas terpisah. |
| **4. Validity & Plausibility** | Ditemukan 1 lagu dengan `tempo == 0` BPM, 2.703 entri dengan `track_popularity == 0`, durasi ekstrem ($< 30\text{ detik}$ atau $> 10\text{ menit}$), serta kemiringan (*skewness*) tinggi pada `instrumentalness` ($2{,}77$), `speechiness` ($1{,}97$), dan `liveness` ($2{,}11$). | Nilai ekstrem memengaruhi rata-rata parametrik dan jarak Euclidean pada analisis multivariat tanpa transformasi skala. |

---

## 4. Task C — Data Cleaning, Transformation & Feature Enrichment

Seluruh langkah pembersihan dan transformasi diimplementasikan secara modular di `src/cleaning.py` dan `src/transformation.py`:

1. **Listwise Deletion pada Metadata Identitas Kosong:** Menghapus 5 baris dengan metadata lagu kosong ($32.833 \rightarrow 32.828$ baris), karena porsinya sangat kecil ($0{,}015\%$) dan identitas lagu tidak dapat dipulihkan secara akurat dari fitur audio semata.
2. **Standardisasi Whitespace & Kanonisasi Artis:** Melakukan pemangkasan spasi (*trimming*) pada seluruh kolom teks dan menyeragamkan kapitalisasi nama artis menggunakan nilai modus berbasis kunci huruf kecil (`artist_key`), menghilangkan seluruh varian penulisan ganda.
3. **Agregasi Konteks Multi-Genre & Deduplikasi Berbasis `track_id`:** Sebelum melakukan deduplikasi, informasi keanggotaan *playlist* diringkas per `track_id` menjadi kolom `genre_all`, `subgenre_all`, `n_genres`, `n_playlists`, dan `genre_scope` (`Single-Genre` vs `Multi-Genre`). Setelah itu, dataset dideduplikasi menjadi **28.352 lagu unik** dengan mempertahankan entri dengan skor popularitas tertinggi.
4. **Ekstraksi Fitur Temporal & Presisi Tanggal:** Mengekstrak indikator presisi tanggal (`date_precision`: `YYYY-MM-DD`, `YYYY-MM`, `YYYY`), tahun rilis numerik (`release_year`), dan pengelompokan dekade (`release_decade`).
5. **Diagnostic Anomaly Flagging:** Menambahkan penanda biner `is_zero_tempo`, `is_extreme_duration`, dan `is_zero_popularity` alih-alih menghapus observasi valid yang bernilai ekstrem.
6. **Transformasi Distribusi, Scaling, & Pengayaan Fitur:**
   - Menerapkan transformasi $\log(1 + x)$ (`log1p`) pada `instrumentalness`, `speechiness`, dan `liveness` untuk meredam *right-skewness*.
   - Menerapkan standardisasi Z-score (`StandardScaler`) pada 8 fitur audio utama (`*_z`).
   - Membentuk fitur turunan `duration_min`, `mood_index` ($\frac{\text{valence} + \text{energy}}{2}$), `popularity_tier`, `genre_avg_popularity`, `popularity_vs_genre`, dan `artist_track_count`.
7. **Eksperimen Sensitivitas Imputasi (Simulasi 10% MCAR pada `danceability`):** Evaluasi terhadap tiga metode imputasi menunjukkan bahwa **KNN Imputer ($k=5$)** memberikan galat prediksi terendah dibandingkan imputasi median global maupun median bersyarat per genre, mengonfirmasi kuatnya keterkaitan multivariat antarfitur audio Spotify.

---

## 5. Task D — Post-Wrangling Validation & Quality Comparison

Setiap eksekusi pipeline diverifikasi secara otomatis melalui rangkaian pengujian *invariant* pada `src/validation.py` (`reports/validation_result.csv` dan `reports/quality_comparison.csv`):

| Metrik Kualitas Data | Sebelum Wrangling (`raw`) | Sesudah Wrangling (`final`) | Status / Perubahan |
| :--- | :---: | :---: | :--- |
| **Total Baris Observasi** | $32.833$ | $28.352$ | Terkonsolidasi ke tingkat lagu unik |
| **Jumlah `track_id` Unik** | $28.352$ | $28.352$ | $100\%$ unik (0 duplikat tersisa) |
| **Baris Duplikat Lagu** | $4.481$ ($13{,}65\%$) | $0$ ($0{,}00\%$) | Dihapus setelah agregasi multi-genre |
| **Missing Values (Kolom Inti)** | $15$ sel (5 baris) | $0$ sel | $100\%$ bebas *missing value* |
| **Varian Kapitalisasi/Spasi Artis** | Terdeteksi | $0$ | Seluruh nama artis kanonik |
| **Tingkat Kelengkapan (Completeness)** | $99{,}985\%$ | $100{,}000\%$ | **PASS** seluruh 6 aturan validasi |

---

## 6. Task E — Ringkasan Temuan Exploratory Data Analysis (EDA)

Berdasarkan dataset akhir (`data/processed/spotify_songs_final.csv`, $n = 28.352$), diperoleh temuan utama untuk ketiga pertanyaan analitis:

1. **Karakteristik Genre & Popularitas (Menjawab AQ1):**
   - **Pop** dan **Latin** menempati peringkat tertinggi dalam rata-rata skor popularitas, sementara **EDM** memiliki median popularitas lebih rendah akibat banyaknya katalog *instrumental/club remix* berskala niche.
   - Dari sisi profil akustik, **EDM** unggul pada *energy* dan *tempo* tertinggi, **Latin** dan **Rap** mendominasi *danceability* dan *valence*, **Rap** memiliki distribusi *speechiness* tertinggi (mencerminkan dominasi vokal ritmis), sedangkan **Rock** dan **R&B** memiliki proporsi *acousticness* dan *instrumentalness* yang lebih tinggi.
2. **Pergeseran Akustik Lintas Dekade (Menjawab AQ2):**
   - Analisis temporal dari dekade 1970-an hingga 2020-an memperlihatkan fenomena **peningkatan *loudness*** (mendekati batas $-5\text{ dB}$ pada rilisan modern), kenaikan *danceability* dan *energy*, serta **penurunan durasi rata-rata lagu** pada dekade 2010-an dan 2020-an seiring perubahan pola konsumsi *streaming* digital.
3. **Pengaruh Cakupan Multi-Genre terhadap Popularitas (Menjawab AQ3):**
   - Lagu yang muncul pada **$\ge 2$ genre (*Multi-Genre*)** secara konsisten mencatat rata-rata dan median `track_popularity` yang lebih tinggi dibandingkan lagu *Single-Genre*. Hal ini menunjukkan bahwa lagu dengan daya tarik lintas-segmen (*crossover appeal*) lebih sering masuk ke berbagai kurasi *playlist* dan meraih jangkauan pendengar yang lebih luas.

---

## 7. Keterbatasan Analisis (Limitations) & Penggunaan AI yang Bertanggung Jawab

### Keterbatasan Analisis
- Label *playlist* (`playlist_genre` dan `playlist_subgenre`) mencerminkan konteks kurasi daftar putar pada dataset dan bukan merupakan klasifikasi genre *ground-truth* tunggal yang independen untuk setiap lagu.
- Penanda pencilan (`is_zero_tempo`, `is_extreme_duration`, `is_zero_popularity`) bersifat diagnostik untuk transparansi analitis dan tidak serta-merta membuktikan kesalahan pencatatan.
- Skor `track_popularity` Spotify bersifat dinamis terhadap waktu; temuan pada laporan ini merepresentasikan cuplikan (*snapshot*) dataset yang dianalisis.
- Analisis eksploratif ini bersifat deskriptif-komparatif dan tidak dimaksudkan untuk menarik kesimpulan hubungan sebab-akibat (*kausalitas*).

### Penggunaan AI yang Bertanggung Jawab
Perangkat berbasis AI digunakan secara terbatas untuk membantu penyusunan draf struktur kode modular, penelusuran galat (*debugging*) migrasi lingkungan Kaggle, serta penyuntingan dokumentasi laporan. Seluruh anggota kelompok telah memeriksa, menjalankan ulang, dan memverifikasi keakuratan seluruh kode, metrik kualitas data, visualisasi, serta interpretasi analitis terhadap dataset sumber.