import csv

# ===== PENGATURAN =====
BOBOT = {"tugas": 0.3, "uts": 0.3, "uas": 0.4}
KKM = 60
BATAS_PREDIKAT = [(85, "A"), (70, "B"), (60, "C"), (50, "D")]  # di bawah 50 = E
KOLOM_CSV = ["nim", "nama", "kelas", "tugas", "uts", "uas",
             "nilai_akhir", "predikat", "status"]

data_siswa = []


# ===== PERHITUNGAN NILAI =====
def hitung_nilai_akhir(tugas, uts, uas):
    return tugas * BOBOT["tugas"] + uts * BOBOT["uts"] + uas * BOBOT["uas"]


def tentukan_predikat(nilai):
    for batas, huruf in BATAS_PREDIKAT:
        if nilai >= batas:
            return huruf
    return "E"


def status_kelulusan(nilai):
    return "Lulus" if nilai >= KKM else "Tidak Lulus"


# ===== INPUT =====
def input_angka(pesan):
    """Minta angka 0-100, ulangi sampai valid."""
    while True:
        try:
            angka = float(input(pesan))
        except ValueError:
            print("Nilai harus angka!")
            continue
        if 0 <= angka <= 100:
            return angka
        print("Nilai harus antara 0 sampai 100!")


def tambah_data():
    while True:
        print("\n--- MASUKAN DATA ---")
        nama = input("Nama        : ")
        nim = input("NIM         : ")
        kelas = input("Kelas       : ")
        tugas = input_angka("Nilai tugas : ")
        uts = input_angka("Nilai UTS   : ")
        uas = input_angka("Nilai UAS   : ")

        akhir = hitung_nilai_akhir(tugas, uts, uas)
        data_siswa.append({
            "nama": nama, "nim": nim, "kelas": kelas,
            "tugas": tugas, "uts": uts, "uas": uas,
            "nilai_akhir": akhir,
            "predikat": tentukan_predikat(akhir),
            "status": status_kelulusan(akhir),
        })
        print("Data berhasil disimpan.")

        print("\n1. Tambah data lagi")
        print("2. Close (kembali ke menu)")
        if input("Pilih: ") != "1":
            break


# ===== TAMPIL DATA =====
def tampilkan_data(data, judul="DATA SISWA"):
    if not data:
        print("\nBelum ada data.")
        return

    print(f"\n===== {judul} =====")
    print(f"{'No':<4}{'NIM':<10}{'Nama':<18}{'Kelas':<8}{'Tugas':>7}{'UTS':>7}"
          f"{'UAS':>7}{'Akhir':>8}{'Pred':>6}  Status")
    print("-" * 85)
    for i, s in enumerate(data, 1):
        print(f"{i:<4}{s['nim']:<10}{s['nama']:<18}{s['kelas']:<8}"
              f"{s['tugas']:>7.1f}{s['uts']:>7.1f}{s['uas']:>7.1f}"
              f"{s['nilai_akhir']:>8.2f}{s['predikat']:>6}  {s['status']}")


# ===== STATISTIK =====
def statistik_kelas(data):
    if not data:
        print("\nBelum ada data untuk dihitung statistiknya.")
        return

    n = len(data)
    rata = lambda kunci: sum(s[kunci] for s in data) / n
    tertinggi = max(data, key=lambda s: s["nilai_akhir"])
    terendah = min(data, key=lambda s: s["nilai_akhir"])
    lulus = sum(s["status"] == "Lulus" for s in data)

    print("\n===== STATISTIK KELAS =====")
    print(f"Jumlah siswa      : {n}")
    print(f"Rata-rata tugas   : {rata('tugas'):.2f}")
    print(f"Rata-rata UTS     : {rata('uts'):.2f}")
    print(f"Rata-rata UAS     : {rata('uas'):.2f}")
    print(f"Rata-rata akhir   : {rata('nilai_akhir'):.2f}")
    print(f"Nilai tertinggi   : {tertinggi['nilai_akhir']:.2f} ({tertinggi['nama']})")
    print(f"Nilai terendah    : {terendah['nilai_akhir']:.2f} ({terendah['nama']})")
    print(f"Lulus             : {lulus} siswa")
    print(f"Tidak lulus       : {n - lulus} siswa")


# ===== SORTING & SEARCHING =====
def bubble_sort(daftar, kunci, menurun=False):
    """Urutkan salinan daftar berdasarkan fungsi kunci (bubble sort)."""
    data = daftar[:]
    n = len(data)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            a, b = kunci(data[j]), kunci(data[j + 1])
            salah_urut = a < b if menurun else a > b
            if salah_urut:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data


def tampilkan_ranking():
    urut = bubble_sort(data_siswa, lambda s: s["nilai_akhir"], menurun=True)
    tampilkan_data(urut, "PERINGKAT KELAS")


def tampilkan_urut_nama():
    urut = bubble_sort(data_siswa, lambda s: s["nama"].lower())
    tampilkan_data(urut, "DATA SISWA (URUT NAMA)")


def cari_data():
    kata = input("Masukkan NIM atau nama: ").strip().lower()
    if not kata:
        print("Kata pencarian tidak boleh kosong.")
        return

    ditemukan = [s for s in data_siswa
                 if s["nim"].lower() == kata or kata in s["nama"].lower()]
    if ditemukan:
        tampilkan_data(ditemukan, "HASIL PENCARIAN")
    else:
        print("Data tidak ditemukan.")


# ===== EKSPOR CSV =====
def simpan_csv():
    if not data_siswa:
        print("Belum ada data untuk disimpan.")
        return

    nama_file = input("Nama file untuk menyimpan (cth: nilai.csv): ").strip()
    try:
        with open(nama_file, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=KOLOM_CSV)
            writer.writeheader()
            for s in data_siswa:
                writer.writerow({**s, "nilai_akhir": round(s["nilai_akhir"], 2)})
        print(f"{len(data_siswa)} data berhasil disimpan ke {nama_file}")
    except OSError as e:
        print(f"Gagal menyimpan file: {e}")


# ===== MENU =====
def menu():
    aksi = {
        "1": tambah_data,
        "2": lambda: tampilkan_data(data_siswa),
        "3": lambda: statistik_kelas(data_siswa),
        "4": tampilkan_ranking,
        "5": tampilkan_urut_nama,
        "6": cari_data,
        "7": simpan_csv,
    }

    while True:
        print("\n===== MENU UTAMA =====")
        print("1. Tambah data      5. Urut nama")
        print("2. Tampilkan data   6. Cari data")
        print("3. Statistik kelas  7. Simpan CSV")
        print("4. Peringkat kelas  0. Keluar")
        pilihan = input("Pilih menu: ")

        if pilihan == "0":
            print("Terima kasih, program selesai.")
            break
        elif pilihan in aksi:
            aksi[pilihan]()
        else:
            print("Pilihan tidak ada, coba lagi.")


menu()