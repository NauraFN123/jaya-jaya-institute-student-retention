Proyek Akhir: Menyelesaikan Permasalahan Perusahaan Edutech (Jaya Jaya Institut)
Business Understanding
Jaya Jaya Institut adalah institusi pendidikan tinggi yang telah berdiri sejak tahun 2000. Meskipun memiliki sejarah panjang, institusi ini menghadapi tantangan besar berupa tingginya angka dropout mahasiswa. Proyek ini bertujuan untuk memanfaatkan data historis guna memahami alasan di balik fenomena ini dan memberikan solusi berbasis data untuk meningkatkan retensi mahasiswa.

Permasalahan Bisnis
Tingginya Angka Dropout: Banyak mahasiswa yang tidak menyelesaikan studi, yang berdampak pada stabilitas operasional institusi.

Identifikasi Faktor Kritis: Perlunya pemetaan faktor dominan (akademik, sosial, ekonomi) yang memicu mahasiswa berhenti kuliah.

Deteksi Dini: Belum adanya sistem otomatis yang dapat memprediksi risiko dropout mahasiswa sebelum mereka memutuskan untuk keluar.

Cakupan Proyek
Data Preprocessing & Engineering: Melakukan pembersihan data dan rekayasa fitur (seperti membuat rasio kelulusan kumulatif).

Exploratory Data Analysis (EDA): Mengidentifikasi hubungan antara performa akademik antar semester dan profil demografi.

Machine Learning Modeling: Membangun model klasifikasi menggunakan algoritma Random Forest untuk memprediksi status mahasiswa.

Dashboard & Prototype: Membuat dashboard interaktif menggunakan Streamlit sebagai alat pantau risiko bagi pihak manajemen.

Persiapan
Sumber data: Dataset berasal dari data internal Jaya Jaya Institut yang mencakup catatan akademik mahasiswa pada akhir semester 1 dan semester 2, serta profil sosial-ekonomi.

Setup environment:

Bash
# Membuat environment baru
python -m venv env
source env/bin/activate  # Untuk Windows: .\env\Scripts\activate

# Instalasi library yang dibutuhkan
pip install pandas numpy streamlit scikit-learn matplotlib seaborn joblib
Business Dashboard
Dashboard bisnis ini dibangun menggunakan Streamlit. Dashboard ini berfungsi untuk:

Menyajikan visualisasi faktor-faktor kunci penyebab dropout.

Memberikan prediksi status mahasiswa secara real-time berdasarkan input pengguna.

Membantu manajemen mengidentifikasi variabel yang paling berpengaruh terhadap keberhasilan mahasiswa.

(Jika Anda men-deploy ke Streamlit Cloud, masukkan linknya di sini. Jika tidak, Anda dapat menulis: "Dashboard dijalankan secara lokal untuk keperluan prototipe.")

Menjalankan Sistem Machine Learning
Untuk menjalankan prototipe sistem machine learning, pastikan file model_dropout.pkl sudah tersedia di direktori yang sama.

Bash
# Menjalankan aplikasi dashboard
streamlit run app.py
Aplikasi akan terbuka di browser. Anda dapat mengisi data parameter mahasiswa (seperti unit yang disetujui, nilai, dan usia) pada sidebar untuk melihat hasil prediksi status mahasiswa.

Conclusion
Berdasarkan analisis yang dilakukan, kegagalan akademik pada tahun pertama adalah prediktor tunggal terkuat terhadap keputusan dropout. Melalui teknik feature engineering, ditemukan bahwa fitur Total_Approved_Rate (rasio kelulusan unit di semester 1 dan 2) menduduki peringkat pertama dalam tingkat kepentingan fitur (feature importance). Hal ini membuktikan adanya "Efek Domino"; mahasiswa yang gagal memahami fondasi di semester awal akan kesulitan di semester selanjutnya hingga akhirnya memutuskan untuk keluar. Faktor usia saat mendaftar juga menunjukkan bahwa mahasiswa dewasa memiliki risiko lebih tinggi, kemungkinan besar karena pembagian fokus dengan tanggung jawab eksternal.

Rekomendasi Action Items
Monitoring Early Warning: Menggunakan model ini untuk memfilter mahasiswa dengan Total Approved Rate di bawah 70% setelah Semester 1 untuk diberikan pendampingan wajib.

Intervensi Akademik Semester 2: Karena Semester 2 adalah masa kritis, perlu adanya program tutorial tambahan bagi mata kuliah dengan tingkat kegagalan tertinggi.

Dukungan Mahasiswa Non-Tradisional: Memberikan fleksibilitas atau modul bimbingan khusus bagi mahasiswa yang mendaftar di usia dewasa (usia > 25 tahun).

Audit Finansial & Beasiswa: Mengintegrasikan status pembayaran UKT sebagai indikator awal bimbingan konseling, karena masalah ekonomi sering kali menjadi akar penurunan performa akademik.