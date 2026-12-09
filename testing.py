import csv

# ===== DATA & PENGATURAN =====
data_siswa = []

bobot_tugas = 0.3
bobot_uts = 0.3
bobot_uas = 0.4
kkm = 60


# ===== BAGIAN PERHITUNGAN NILAI =====
def hitung_nilai_akhir(tugas, uts, uas):
    return (tugas * bobot_tugas) + (uts * bobot_uts) + (uas * bobot_uas)


def tentukan_predikat(nilai_akhir):
    if nilai_akhir >= 85:
        return "A"
    elif nilai_akhir >= 70:
        return "B"
    elif nilai_akhir >= 60:
        return "C"
    elif nilai_akhir >= 50:
        return "D"
    else:
        return "E"


def status_kelulusan(nilai_akhir):
    if nilai_akhir >= kkm:
        return "Lulus"
    else:
        return "Tidak Lulus"


# ===== BAGIAN INPUT =====
def input_angka(pesan):
    """Minta input angka 0-100, ulangi sampai valid."""
    while True:
        try:
            angka = float(input(pesan))
            if 0 <= angka <= 100:
                return angka
            print("Nilai harus antara 0 sampai 100!")
        except ValueError:
            print("Nilai harus angka!")


def tambah_data():
    while True:
        print("\n--- MASUKAN DATA ---")
        nama = input("Nama        : ")
        nim = input("NIM         : ")
        kelas = input("Kelas       : ")
        tugas = input_angka("Nilai tugas : ")
        uts = input_angka("Nilai UTS   : ")
        uas = input_angka("Nilai UAS   : ")

        nilai_akhir = hitung_nilai_akhir(tugas, uts, uas)

        data_siswa.append({
            "nama": nama,
            "nim": nim,
            "kelas": kelas,
            "tugas": tugas,
            "uts": uts,
            "uas": uas,
            "nilai_akhir": nilai_akhir,
            "predikat": tentukan_predikat(nilai_akhir),
            "status": status_kelulusan(nilai_akhir)
        })

        print("Data berhasil disimpan.")

        print("\n1. Tambah data lagi")
        print("2. Close (kembali ke menu)")
        if input("Pilih: ") != "1":
            break


# ===== BAGIAN TAMPIL DATA =====
def tampilkan_data(data):
    if not data:
        print("\nBelum ada data.")
        return

    print("\n===== DATA SISWA =====")
    print(f"{'No':<4}{'NIM':<10}{'Nama':<18}{'Kelas':<8}{'Tugas':>7}{'UTS':>7}{'UAS':>7}{'Akhir':>8}{'Pred':>6}  Status")
    print("-" * 85)
    for i, s in enumerate(data, 1):
        print(f"{i:<4}{s['nim']:<10}{s['nama']:<18}{s['kelas']:<8}"
              f"{s['tugas']:>7.1f}{s['uts']:>7.1f}{s['uas']:>7.1f}"
              f"{s['nilai_akhir']:>8.2f}{s['predikat']:>6}  {s['status']}")


# ===== BAGIAN STATISTIK, SORTING & SEARCHING =====
def statistik_kelas(data):
    if not data:
        print("\nBelum ada data untuk dihitung statistiknya.")
        return

    total = 0
    total_tugas = 0
    total_uts = 0
    total_uas = 0
    tertinggi = data[0]
    terendah = data[0]
    jumlah_lulus = 0

    for siswa in data:
        nilai = siswa["nilai_akhir"]
        total += nilai
        total_tugas += siswa["tugas"]
        total_uts += siswa["uts"]
        total_uas += siswa["uas"]
        if nilai > tertinggi["nilai_akhir"]:
            tertinggi = siswa
        if nilai < terendah["nilai_akhir"]:
            terendah = siswa
        if siswa["status"] == "Lulus":
            jumlah_lulus += 1

    n = len(data)
    print("\n===== STATISTIK KELAS =====")
    print(f"Jumlah siswa      : {n}")
    print(f"Rata-rata tugas   : {total_tugas / n:.2f}")
    print(f"Rata-rata UTS     : {total_uts / n:.2f}")
    print(f"Rata-rata UAS     : {total_uas / n:.2f}")
    print(f"Rata-rata akhir   : {total / n:.2f}")
    print(f"Nilai tertinggi   : {tertinggi['nilai_akhir']:.2f} ({tertinggi['nama']})")
    print(f"Nilai terendah    : {terendah['nilai_akhir']:.2f} ({terendah['nama']})")
    print(f"Lulus             : {jumlah_lulus} siswa")
    print(f"Tidak lulus       : {n - jumlah_lulus} siswa")


# mengurutkan berdasarkan nilai akhir (bubble sort, menurun)
def bubble_sort_nilai(daftar):
    data = daftar[:]
    n = len(data)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if data[j]["nilai_akhir"] < data[j + 1]["nilai_akhir"]:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data


# mengurutkan berdasarkan nama (bubble sort, A-Z)
def bubble_sort_nama(daftar):
    data = daftar[:]
    n = len(data)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if data[j]["nama"].lower() > data[j + 1]["nama"].lower():
                data[j], data[j + 1] = data[j + 1], data[j]
    return data


def tampilkan_ranking(data):
    if not data:
        print("\nBelum ada data.")
        return
    urut = bubble_sort_nilai(data)
    print("\n===== PERINGKAT KELAS =====")
    print(f"{'No':<4}{'NIM':<10}{'Nama':<20}{'Nilai Akhir':<12}{'Predikat':<9}Status")
    for i, s in enumerate(urut, 1):
        print(f"{i:<4}{s['nim']:<10}{s['nama']:<20}{s['nilai_akhir']:<12.2f}{s['predikat']:<9}{s['status']}")


# mencari data berdasarkan NIM atau nama
def cari_data(kata):
    kata = kata.strip().lower()
    if not kata:
        print("Kata pencarian tidak boleh kosong.")
        return []

    ditemukan = []
    for siswa in data_siswa:
        if siswa["nim"].lower() == kata or kata in siswa["nama"].lower():
            ditemukan.append(siswa)

    if ditemukan:
        tampilkan_data(ditemukan)
    else:
        print("Data tidak ditemukan.")
    return ditemukan


# ===== BAGIAN EKSPOR CSV =====
def simpan_csv():
    if not data_siswa:
        print("Belum ada data untuk disimpan.")
        return

    nama_file = input("Nama file untuk menyimpan (cth: nilai.csv): ").strip()
    try:
        with open(nama_file, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["nim", "nama", "kelas", "tugas", "uts", "uas",
                             "nilai_akhir", "predikat", "status"])
            for s in data_siswa:
                writer.writerow([s["nim"], s["nama"], s["kelas"], s["tugas"], s["uts"],
                                 s["uas"], round(s["nilai_akhir"], 2), s["predikat"], s["status"]])
        print(f"{len(data_siswa)} data berhasil disimpan ke {nama_file}")
    except OSError as e:
        print(f"Gagal menyimpan file: {e}")


# ===== BAGIAN MENU =====
def tampil_menu():
    print("\n===== MENU UTAMA =====")
    print("1. Tambah data      5. Urut nama")
    print("2. Tampilkan data   6. Cari data")
    print("3. Statistik kelas  7. Simpan CSV")
    print("4. Peringkat kelas  0. Keluar")


def menu():
    while True:
        tampil_menu()
        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_data()
        elif pilihan == "2":
            tampilkan_data(data_siswa)
        elif pilihan == "3":
            statistik_kelas(data_siswa)
        elif pilihan == "4":
            tampilkan_ranking(data_siswa)
        elif pilihan == "5":
            tampilkan_data(bubble_sort_nama(data_siswa))
        elif pilihan == "6":
            cari_data(input("Masukkan NIM atau nama: "))
        elif pilihan == "7":
            simpan_csv()
        elif pilihan == "0":
            print("Terima kasih, program selesai.")
            break
        else:
            print("Pilihan tidak ada, coba lagi.")


menu()