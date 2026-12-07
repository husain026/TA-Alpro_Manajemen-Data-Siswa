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