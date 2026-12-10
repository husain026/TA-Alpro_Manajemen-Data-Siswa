# ===== BAGIAN PERAN 4 —: ekspor TXT =====
def simpan_txt():
    if not data_siswa:
        print("Belum ada data untuk disimpan.")
        return

    nama_file = input("Nama file untuk menyimpan (cth: nilai.txt): ").strip()
    try:
        with open(nama_file, "w") as f:
            for s in data_siswa:
                f.write(f"NIM: {s['nim']} | Nama: {s['nama']} | Kelas: {s['kelas']} | "
                        f"Tugas: {s['tugas']} | UTS: {s['uts']} | UAS: {s['uas']} | "
                        f"Nilai Akhir: {round(s['nilai_akhir'], 2)} | "
                        f"Predikat: {s['predikat']} | Status: {s['status']}\n")
        print(f"{len(data_siswa)} data berhasil disimpan ke {nama_file}")
    except OSError as e:
        print(f"Gagal menyimpan file: {e}")