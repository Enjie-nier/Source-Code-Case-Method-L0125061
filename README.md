# CM DAA 2026 • Rafi Alfarisy Nagisa Putra (L0125061)

Ekstrak ZIP. Jalankan dari folder yang memuat empat berkas Python dengan Python 3.12 tanpa opsi -O agar pemeriksaan assert tetap aktif. Di Windows, perintah python dapat diganti dengan py -3.12. Empat program utama hanya memakai pustaka standar.

    python -X utf8 soal1.py
    python -X utf8 soal2.py
    python -X utf8 soal3.py
    python -X utf8 soal4.py

Hasil acuan tersimpan dalam hasil_uji/. Bila ada AssertionError, periksa perubahan input atau implementasi. Semua pengujian dilakukan dalam lingkungan eksekusi AI. Tidak ada pengukuran kecepatan.

1. soal1.py menguji tiga pemicu pada kode lama yang dibatasi 20 langkah, empat tabel (i,j,mid,A(mid)), dan larik terurut dengan duplikasi. Satu probe berarti satu pemeriksaan elemen tengah.
2. soal2.py mencetak node beserta path nomor kelas, matriks A, reduksi r dan c, elemen induk edge, lower bound lb dan agenda sesudah pemilihan. Rekaman DP ialah (k,S,[(j,ongkos,sisa)],nilai,pilihan). Seluruh bound dicek terhadap permutasi lengkap pada prefiks yang sama.
3. soal3.py menggunakan jalur dalam urutan alami (SAD berarti S ke A ke D). Setiap entri menyimpan (jalur,g,pembanding). Entri tujuan diambil tetapi tidak diekspansi. Floyd-Warshall menguji jarak 7 simpul pada 10 varian.
4. soal4.py menyimpan lima koefisien biaya, profit dan tarif simulasi dari subinstansi. Input berupa biaya dan nilai positif, modal nonnegatif. Hasil berupa (profit,biaya,SKU). Metrik DP adalah (FPB,kapasitas tereduksi,evaluasi kandidat,penulisan yang memperbaiki nilai). B&B menghitung semua anak, termasuk yang langsung gagal anggaran. Log mencatat nomor terpilih, profit terbaik sesudah pemrosesan dan agenda. Status biaya berarti tidak layak, batas berarti tidak memperbaiki incumbent. Batas memakai Fraction. B&B hanya perlu memperoleh satu optimum.

## Reproduksi opsional dari proyek kelompok 4

Gunakan salinan proyek asli yang diizinkan. Arsip penuh dan data mentah tidak disertakan. Sumber tim https://github.com/Dakatraaa/Source-Code-Projek-DAA-kelompok-4 . Versi yang diuji berasal dari Final_Project_DAA_Kelompok_4.zip, direktori 01_Program_Demonstrasi dengan data/, src/ dan experiment_config.json. Uji dengan NumPy 2.3.5 dan psutil 7.2.2.

    python -m pip install -r requirements.txt
    python -X utf8 cek_proyek.py "lokasi/01_Program_Demonstrasi"

Skrip opsional membaca data/derived/optimization_dataset.csv, menyaring W79, ma4 dan S4_42, mengurutkan SKU lalu mengambil lima nomor terkecil. Modal ialah separuh total biaya dibulatkan ke bawah. Skrip memeriksa MA4 minggu 75–78 dari data/data_processed.csv, tarif PCG64(42) antara 50 dan 70 inklusif, pembulatan half-up dan koefisien. Selanjutnya skrip memanggil src.solver.solve asli dan membandingkan daftar SKU, biaya dan profit dengan implementasi skalar. Diperlukan struktur modul asli tim. Gunakan lingkungan yang memadai untuk batas memori kode tim.

ZIP ini berisi kode ujian individu. Untuk pengumpulan, unggah hanya materi yang boleh dibagikan ke repositori yang dapat diakses dosen.

Repositori tim bersifat publik saat pemeriksaan. Commit c6a2ab3 memuat kode awal dan 7fd4d6d menambahkan daftar anggota. Dataset tidak ada dalam repo tim. Jika menggunakan versi GitHub, ikuti README tim untuk mengambil berkas dari https://demandprediction.github.io/dataset.html dan menyiapkan data/data_processed.csv. Jalankan python run_all.py --cepat di direktori proyek tim untuk membentuk data turunan sebelum memakai cek_proyek.py. Prosedur yang diuji di sini menggunakan direktori arsip final yang telah memuat data turunan.
