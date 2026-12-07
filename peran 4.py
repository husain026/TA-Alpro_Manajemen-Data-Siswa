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