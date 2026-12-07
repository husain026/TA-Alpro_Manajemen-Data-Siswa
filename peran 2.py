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
