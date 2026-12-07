# ===== DATA =====
data_siswa = []   


# ===== BAGIAN INPUT =====
def tambah_data():
    while True:
        print("\n--- MASUKAN DATA ---")
        nama = input("Nama  : ")
        nim = input ("nim : ")
        kelas = input("Kelas : ")
        tugas = input ("masukan nilai tugas :")
        uts = input ("masukan nilai uts :")
        nilai_akhir = input("masukan nilai akhir :")




       
        while True:
            try:
                nilai = float(input("Nilai : "))
                break
            except ValueError:
                print("Nilai harus angka!")

        data_siswa.append({
    "nama": nama,
    "kelas": kelas,
    "nim": nim,
    "tugas": tugas,
    "uts": uts,
    "nilai_akhir": nilai_akhir
})

        print("Data berhasil disimpan.")

        print("\n1. Tambah data lagi")
        print("2. Close (kembali ke menu)")
        if input("Pilih: ") != "1":
            break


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
            pass   # nanti isi: tampilkan_data()
        elif pilihan == "3":
            pass   # nanti isi: statistik_kelas()
        elif pilihan == "4":
            pass   # nanti isi: peringkat_kelas()
        elif pilihan == "5":
            pass   # nanti isi: urut_nama()
        elif pilihan == "6":
            pass   # nanti isi: cari_data()
        elif pilihan == "7":
            import csv
        elif pilihan == "0":
            print("Terima kasih, program selesai.")
            break
        else:
            print("Pilihan tidak ada, coba lagi.")



menu()

bobot_tugas = 0.3
bobot_uts = 0.3
bobot_uas = 0.4
kkm = 60

def hitung_nilai_akhir(tugas, uts, uas):
    nilai_akhir = (tugas*bobot_tugas) + (uts*bobot_uts) + (uas*bobot_uas)
    return nilai_akhir

def tentukan_predikat(nilai_akhir):
    if nilai_akhir >=85:
        return "A"
    elif nilai_akhir >=70:
        return "B"
    elif nilai_akhir >=60:
        return "C"
    elif nilai_akhir >=50:
        return "D"
    else:
        return "E"

def status_kelulusan(nilai_akhir):
    if nilai_akhir >= kkm:
        return "Lulus"
    else:
        return "Tidak Lulus"
# PERAN 3 - HUSAIN: Statistik Kelas, Sorting Peringkat & Searching

#script untuk menghitung statistik kelas
def statistik_kelas(data):
    if not data:
        print("\nBelum ada data untuk dihitung statistiknya.")
        return

    total = 0
    tertinggi = data[0]
    terendah = data[0]
    jumlah_lulus = 0

    for siswa in data:
        nilai = siswa["nilai_akhir"]
        total += nilai
        if nilai > tertinggi["nilai_akhir"]:
            tertinggi = siswa
        if nilai < terendah["nilai_akhir"]:
            terendah = siswa
        if siswa["status"] == "Lulus":
            jumlah_lulus += 1

    rata_rata = total / len(data)
    print("\n===== STATISTIK KELAS =====")
    print(f"Rata-rata kelas   : {rata_rata:.2f}")
    print(f"Nilai tertinggi   : {tertinggi['nilai_akhir']:.2f} "
          f"({tertinggi['nama']})")
    print(f"Nilai terendah    : {terendah['nilai_akhir']:.2f} "
          f"({terendah['nama']})")
    print(f"Lulus             : {jumlah_lulus} siswa")
    print(f"Tidak lulus       : {len(data) - jumlah_lulus} siswa")

#fungsi untuk mengurutkan data berdasarkan nilai (bubble sort, menurun)
def bubble_sort_nilai(daftar):
    data = daftar[:]
    n = len(data)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if data[j]["nilai_akhir"] < data[j + 1]["nilai_akhir"]:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data

#fungsi untuk mengurutkan data berdasarkan nama 
def bubble_sort_nama(daftar):
    n = len(daftar)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if daftar[j]["nama"].lower() > daftar[j + 1]["nama"].lower():
                daftar[j], daftar[j + 1] = daftar[j + 1], daftar[j]
    return daftar

#fungsi untuk menampilkan peringkat kelas
def tampilkan_ranking(data):
    if not data:
        print("\nBelum ada data.")
        return
    urut = bubble_sort_nilai(data)
    print("\n===== PERINGKAT KELAS =====")
    print(f"{'No':<4}{'NIS':<10}{'Nama':<20}{'Nilai Akhir':<12}{'Predikat':<9}Status")
    for i, s in enumerate(urut, 1):
        print(f"{i:<4}{s['nis']:<10}{s['nama']:<20}{s['nilai_akhir']:<12.2f}{s['predikat']:<9}{s['status']}")


#fungsi untuk mencari data berdasarkan NIM
def cari_data(kata):
    kata = kata.strip().lower()
    if not kata:
        print("Kata pencarian tidak boleh kosong.")
        return []

    ditemukan = []
    for siswa in data_siswa:
        if siswa["nim"].lower() == kata or kata in siswa["nama"].lower():
            ditemukan.append(siswa)
            print(siswa)

    if not ditemukan:
        print("Data tidak ditemukan.")
    return ditemukan

# ===== BAGIAN PERAN 4 —: ekspor CSV =====
import csv

def simpan_csv():
    nama_file = input("Nama file untuk menyimpan (cth: nilai.csv): ").strip()
    try:
        with open(nama_file, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["nim", "nama", "tugas", "uts", "uas", "nilai_akhir", "predikat", "status"])
            for s in data_siswa:
                writer.writerow([s["nim"], s["nama"], s["tugas"], s["uts"], s["uas"],
                                 s["nilai_akhir"], s["predikat"], s["status"]])
        print(f"{len(data_siswa)} data berhasil disimpan ke {nama_file}")
    except OSError as e:
        print(f"Gagal menyimpan file: {e}")