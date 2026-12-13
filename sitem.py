#predikat satria
BOBOT = {"tugas": 0.3, "uts": 0.3, "uas": 0.4}
KKM = 60
BATAS_PREDIKAT = [(85, "A"), (70, "B"), (60, "C"), (50, "D")]

data_siswa = []


# ===== PERHITUNGAN NILAI ===== amris
def hitung_nilai_akhir(tugas, uts, uas):
    return tugas * BOBOT["tugas"] + uts * BOBOT["uts"] + uas * BOBOT["uas"]

def tentukan_predikat(nilai):
    for batas, huruf in BATAS_PREDIKAT:
        if nilai >= batas:
            return huruf
    return "E"

def status_kelulusan(nilai):
    return "Lulus" if nilai >= KKM else "Tidak Lulus"

# ===== INPUT ===== satria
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

def input_teks(pesan):
    """Minta teks, ulangi kalau kosong."""
    while True:
        teks = input(pesan).strip()
        if teks:
            return teks
        print("Isian tidak boleh kosong!")

def nim_sudah_ada(nim):
    return any(s["nim"] == nim for s in data_siswa)

def tambah_data():
    while True:
        print("\n--- MASUKKAN DATA ---")
        nama = input_teks("Nama        : ")
        while True:
            nim = input_teks("NIM         : ")
            if nim_sudah_ada(nim):
                print("NIM sudah terdaftar, gunakan NIM lain!")
            else:
                break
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

# ===== TAMPIL DATA ===== amris
def tampilkan_data(data, judul="DATA SISWA"):
    if not data:
        print("Belum ada data.")
        return
    print(f"\n===== {judul} =====")
    for s in data:
        print("NIM:", s["nim"])
        print("Nama:", s["nama"])
        print("Kelas:", s["kelas"])
        print("Tugas:", s["tugas"], "| UTS:", s["uts"], "| UAS:", s["uas"])
        print("Nilai Akhir:", round(s["nilai_akhir"], 2),
              "| Predikat:", s["predikat"], "| Status:", s["status"])
        print("-" * 30)

# ===== STATISTIK ===== amris
def statistik_kelas(data):
    if not data:
        print("Belum ada data.")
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
    print("Jumlah siswa    :", len(data))
    print("Rata-rata kelas :", round(rata_rata, 2))
    print("Nilai tertinggi :", round(tertinggi["nilai_akhir"], 2), "(", tertinggi["nama"], ")")
    print("Nilai terendah  :", round(terendah["nilai_akhir"], 2), "(", terendah["nama"], ")")
    print("Lulus           :", jumlah_lulus, "siswa")
    print("Tidak lulus     :", len(data) - jumlah_lulus, "siswa")

# ===== SORTING & SEARCHING ===== husein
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
    ketemu = []
    for s in data_siswa:
        if kata in s["nim"].lower() or kata in s["nama"].lower():
            ketemu.append(s)
    if not ketemu:
        print("Data tidak ditemukan.")
        return
    tampilkan_data(ketemu, "HASIL PENCARIAN")

# ===== EKSPOR txt ===== risky pler
def simpan_txt():
    if not data_siswa:
        print("Belum ada data untuk disimpan.")
        return

    nama_file = input("Nama file untuk menyimpan (cth: nilai.txt): ").strip()
    if not nama_file:
        print("Nama file tidak boleh kosong.")
        return
    try:
        with open(nama_file, "w", encoding="utf-8") as f:
            for s in data_siswa:
                f.write(f"NIM: {s['nim']} | Nama: {s['nama']} | Kelas: {s['kelas']} | "
                        f"Tugas: {s['tugas']} | UTS: {s['uts']} | UAS: {s['uas']} | "
                        f"Nilai Akhir: {round(s['nilai_akhir'], 2)} | "
                        f"Predikat: {s['predikat']} | Status: {s['status']}\n")
        print(f"{len(data_siswa)} data berhasil disimpan ke {nama_file}")
    except OSError as e:
        print(f"Gagal menyimpan file: {e}")

# ===== MENU ===== bagian satria
def tampil_menu():
    print("\n===== MENU UTAMA =====")
    print("1. Tambah data      5. Urut nama")
    print("2. Tampilkan data   6. Cari data")
    print("3. Statistik kelas  7. Simpan file txt")
    print("4. Peringkat kelas  0. Keluar")

def menu():
    while True:
        tampil_menu()
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tambah_data()
        elif pilihan == "2":
            tampilkan_data(data_siswa)
        elif pilihan == "3":
            statistik_kelas(data_siswa)
        elif pilihan == "4":
            tampilkan_ranking()
        elif pilihan == "5":
            tampilkan_urut_nama()
        elif pilihan == "6":
            cari_data()
        elif pilihan == "7":
            simpan_txt()
        elif pilihan == "0":
            print("Terima kasih, program selesai.")
            break
        else:
            print("Pilihan tidak ada, coba lagi.")


menu()