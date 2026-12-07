# ===== DATA =====
data_siswa = []   


# ===== BAGIAN INPUT =====
def tambah_data():
    while True:
        print("\n--- MASUKAN DATA ---")
        nama = input("Nama  : ")
        nim = input ("nim : ")
        kelas = input("Kelas : ")
        tugas = input ("masukan nilai tugas")
        uts = input ("masukan nilai uts")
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
            pass   # nanti isi: simpan_csv()
        elif pilihan == "0":
            print("Terima kasih, program selesai.")
            break
        else:
            print("Pilihan tidak ada, coba lagi.")



menu()