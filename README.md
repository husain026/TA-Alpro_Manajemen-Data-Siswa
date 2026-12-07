# Sistem Manajemen Data Nilai & Ranking Siswa

Program Python untuk mengelola data nilai siswa: menghitung nilai akhir,
menentukan predikat dan status kelulusan, menampilkan peringkat kelas,
mencari data siswa, serta menyimpan dan memuat data lewat file CSV.

Dibuat sebagai Tugas Akhir mata kuliah Algoritma dan Pemrograman,
Universitas Tiga Serangkai.

## Anggota Kelompok

| Peran | Nama | Tugas |
|-------|------|-------|
| Ketua / Peran 3 | Ahmad Husain Arrosyid | Statistik kelas, sorting peringkat & searching |
| Peran 1 | Satria | Deklarasi & input data |
| Peran 2 | Amris | Kalkulasi nilai akhir, predikat & status kelulusan |
| Peran 4 | Rizky | Ekspor file CSV & error handling |

## Fitur

1. Tambah data siswa (NIS, nama, nilai tugas, UTS, UAS)
2. Tampilkan semua data siswa
3. Statistik kelas (rata-rata, nilai tertinggi/terendah, jumlah lulus/tidak lulus)
4. Peringkat kelas (diurutkan berdasarkan nilai akhir, tertinggi ke terendah)
5. Urutkan data berdasarkan nama (A–Z)
6. Cari data siswa berdasarkan NIS atau nama
7. Simpan data ke file CSV

## Ketentuan Penilaian

- Bobot nilai: Tugas 30%, UTS 30%, UAS 40%
- KKM: 60 (nilai akhir >= 60 dinyatakan Lulus)
- Predikat: A (>= 85), B (>= 70), C (>= 60), D (>= 50), E (< 50)
- Sorting: Bubble Sort (manual)
- Searching: Linear Search

## Struktur Branch

Setiap peran dikerjakan di branch-nya masing-masing:

- `main` — kode utama yang sudah di-review dan di-merge oleh ketua
- `peran-1` — deklarasi & input data
- `peran-2` — kalkulasi nilai akhir, predikat & status kelulusan
- `peran-3` — statistik kelas, sorting peringkat & searching
- `peran-4` — ekspor file CSV & error handling

## Cara Menjalankan

```bash
python sistem_nilai_ranking.py
```

Dibutuhkan Python 3. Tanpa library tambahan.

## Cara Berkolaborasi

```bash
# 1. Clone repository (sekali di awal)
git clone https://github.com/husain026/TA-Alpro_Manajemen-Data-Siswa.git

# 2. Masuk ke folder proyek
cd TA-Alpro_Manajemen-Data-Siswa

# 3. Pindah ke branch peranmu (contoh: peran-3)
git checkout peran-3

# 4. Kerjakan bagianmu, lalu commit dan push ke branch-mu
git add .
git commit -m "menambah fungsi sorting peringkat"
git push origin peran-3

# 5. Buka Pull Request ke main di GitHub, tunggu review dan merge dari ketua
```

Aturan kerja:

- Jangan push langsung ke `main`.
- Jangan edit file atau branch peran orang lain.
- Selalu `git pull` sebelum mulai kerja, supaya dapat kode terbaru.
- Kalau mau push, kabari dulu di grup supaya tidak tabrakan.
