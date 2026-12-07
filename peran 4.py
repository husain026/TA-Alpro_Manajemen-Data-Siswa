import csv

# ===== BAGIAN PERAN 4 ekspor / impor CSV =====
def simpan_csv():
    nama_file = input("Nama file untuk menyimpan (cth: nilai.csv): ").strip()
    try:
        with open(nama_file, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["nama", "kelas", "nilai"])
            for s in data_siswa:
                writer.writerow([s["nama"], s["kelas"], s["nilai"]])
        print(f"{len(data_siswa)} data berhasil disimpan ke {nama_file}")
    except OSError as e:
        print(f"Gagal menyimpan file: {e}")


def muat_csv():
    nama_file = input("Nama file yang dimuat (cth: nilai.csv): ").strip()
    try:
        with open(nama_file, "r") as f:
            reader = csv.DictReader(f)
            data_siswa.clear()
            for baris in reader:
                data_siswa.append({
                    "nama": baris["nama"],
                    "kelas": baris["kelas"],
                    "nilai": float(baris["nilai"]),
                })
        print(f"{len(data_siswa)} data berhasil dimuat dari {nama_file}")
    except FileNotFoundError:
        print("File tidak ditemukan.")
    except (ValueError, KeyError):
        print("Format file tidak sesuai.")# PERAN 4 - RIZKY: Ekspor File CSV & Error Handling
# (Isi dengan kodemu di sini)
