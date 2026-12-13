# ===== DATA =====
data_siswa = []   


# ===== BAGIAN INPUT =====
 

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
            pass   # nanti isi: simpan_csv()
        elif pilihan == "0":
            print("Terima kasih, program selesai.")
            break
        else:
            print("Pilihan tidak ada, coba lagi.")



menu()

BOBOT = {"tugas": 0.3, "uts": 0.3, "uas": 0.4}
KKM = 60
BATAS_PREDIKAT = [(85, "A"), (70, "B"), (60, "C"), (50, "D")]

def input_angka(pesan):
    while True:
        try:
            angka = float(input(pesan))
            if 0 <= angka <= 100:
                return angka
            print("Nilai harus antara 0 sampai 100!")
        except ValueError:
            print("Nilai harus angka!")
def input_teks(pesan):
    teks = input(pesan)
    while teks == "":
        print("Isian tidak boleh kosong!")
        teks = input(pesan)
    return teks
def nim_sudah_ada(nim):
    for s in data_siswa:
        if s["nim"] == nim:
            return True
    return False

def tambah_data():
    while True:
        print("\n--- MASUKKAN DATA ---")
        nama = input_teks("Nama        : ")
        nim = input_teks("NIM         : ")
        while nim_sudah_ada(nim):
            print("NIM sudah terdaftar, gunakan NIM lain!")
            nim = input_teks("NIM         : ")
        kelas = input_teks("Kelas       : ")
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