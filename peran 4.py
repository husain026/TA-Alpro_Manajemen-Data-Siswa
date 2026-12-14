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

def muat_txt():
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