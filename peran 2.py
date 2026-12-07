BOBOT_TUGAS = 0.3
BOBOT_UTS = 0.3
BOBOT_UAS = 0.4
KKM = 60

def hitung_nilai_akhir(tugas, uts, uas):
    nilai_akhir = (tugas*BOBOT_TUGAS) + (uts*BOBOT_UTS) + (uas*BOBOT_UAS)
    return nilai_akhir

def tentukan_predikat(nilai_akhir):
    if nilai_akhir >=85:
        return "A"
    elif nilai_akhir >=70:
        return "B"
    elif nilai_akhir >=60:
        return "C"
    else:
        return "D"

def status_kelulusan(nilai_akhir):
    if nilai_akhir >= KKM:
        return "lulus"
    else:
        return "tidak lulus"
