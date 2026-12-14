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

def ambil_nilai(s):
    return s["nilai_akhir"]

def ambil_nama(s):
    return s["nama"].lower()

def ranking():
    urut = bubble_sort(data_siswa, ambil_nilai, menurun=True)
    print("\n===== PERINGKAT KELAS =====")
    if not urut:
        print("Belum ada data.")
        return
    nomor = 1
    for s in urut:
        print(f"{nomor}. {s['nama']} - {s['nilai_akhir']}")
        nomor += 1

def urut_nama():
    urut = bubble_sort(data_siswa, ambil_nama)
    print("\n===== DATA SISWA (URUT NAMA) =====")
    if not urut:
        print("Belum ada data.")
        return
    for s in urut:
        print(f"{s['nama']} - {s['kelas']}")

def cari_data():
    kata = input("Masukkan nim atau nama: ").strip().lower()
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
    print("\n===== HASIL PENCARIAN =====")
    tampilkan_data(ketemu)

# ===== EKSPOR & IMPOR txt ===== rizky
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

def muat_file():
    nama_file = input("Nama file untuk dimuat (cth: nilai.txt): ").strip()
    if not nama_file:
        print("Nama file tidak boleh kosong.")
        return

    berhasil = 0
    dilewati = 0

    try:
        with open(nama_file, "r", encoding="utf-8") as f:
            for baris in f:
                baris = baris.strip()
                if not baris or baris.lower().startswith("nim,"):
                    continue

                try:
                    if " | " in baris:
                        # Format hasil ekspor menu 7
                        bagian = {}
                        for item in baris.split(" | "):
                            kunci, nilai = item.split(": ", 1)
                            bagian[kunci] = nilai

                        nim = bagian["NIM"].strip()
                        nama = bagian["Nama"].strip()
                        kelas = bagian["Kelas"].strip()
                        tugas = float(bagian["Tugas"])
                        uts = float(bagian["UTS"])
                        uas = float(bagian["UAS"])
                    else:
                        # Format input sederhana: nim,nama,kelas,tugas,uts,uas
                        kolom = [x.strip() for x in baris.split(",")]
                        if len(kolom) != 6:
                            raise ValueError

                        nim, nama, kelas = kolom[0], kolom[1], kolom[2]
                        tugas = float(kolom[3])
                        uts = float(kolom[4])
                        uas = float(kolom[5])

                    if not nim or not nama or not kelas:
                        raise ValueError

                    if nim_sudah_ada(nim):
                        dilewati += 1
                        continue

                    akhir = hitung_nilai_akhir(tugas, uts, uas)
                    data_siswa.append({
                        "nama": nama,
                        "nim": nim,
                        "kelas": kelas,
                        "tugas": tugas,
                        "uts": uts,
                        "uas": uas,
                        "nilai_akhir": akhir,
                        "predikat": tentukan_predikat(akhir),
                        "status": status_kelulusan(akhir),
                    })
                    berhasil += 1
                except (KeyError, ValueError):
                    dilewati += 1
    except FileNotFoundError:
        print(f"File {nama_file} tidak ditemukan.")
        return
    except OSError as e:
        print(f"Gagal membuka file: {e}")
        return

    print(f"{berhasil} data berhasil dimuat dari {nama_file}.")
    if dilewati:
        print(f"{dilewati} baris dilewati karena NIM sudah ada atau formatnya tidak valid.")

# ===== MENU ===== bagian satria
def tampil_menu():
    print("\n===== MENU UTAMA =====")
    print("1. Tambah data       2. Tampilkan data")
    print("3. Statistik kelas   4. Peringkat kelas")
    print("5. Urut nama         6. Cari data")
    print("7. Simpan file txt   8. Muat file txt")
    print("0. Keluar")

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
            ranking()
        elif pilihan == "5":
            urut_nama()
        elif pilihan == "6":
            cari_data()
        elif pilihan == "7":
            simpan_txt()
        elif pilihan == "8":
            muat_file()
        elif pilihan == "0":
            print("Terima kasih, program selesai.")
            break
        else:
            print("Pilihan tidak ada, coba lagi.")


menu()