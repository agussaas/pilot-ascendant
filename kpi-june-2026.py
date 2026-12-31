def baca(teks):
    """Format: NAMA KPI AVERAGE TIER; ..."""
    hasil = {}
    for item in teks.split(";"):
        if item.strip():
            nama, k, a, t = item.split()
            hasil[nama.upper()] = (float(k), float(a), t)
    return hasil

# ===== Data Juni (NT = No Tier, NTB = No Tier Baru) =====
data = baca("""Yaqin 87.54 97.47 2; Ghozi 85.55 82.63 1; Yoga 83.25 89.22 1; Kun 81.91 101.47 3;
Arstria 81.47 104.50 3; Aji 80.98 77.16 NTB; Yazid 78.73 102.82 3; Dwi 77.70 86.84 1;
Arsif 77.20 69.79 NTB; Ahmad 74.69 71.84 NT; Fandi 73.33 67.66 NTB; Apin 72.94 61.28 NTB;
Shofa 70.49 79.39 0; Bayu 69.49 77.14 0; Nico 69.10 76.47 0; Aqil 66.16 66.67 NTB;
Agus 65.27 65.27 NTB; Rangga 60.79 60.79 NT""")

SEMUA = sorted(data)

def cek(nama):
    n = nama.upper()
    if n not in data:
        print("Nama tidak ditemukan:", nama)
        return
    k, a, t = data[n]
    print(n)
    print(f"{'Bulan':<6}{'KPI':>9}{'Average':>9}{'Tier':>6}  Keterangan")
    print(f"{'Jun':<6}{k:>9.2f}{a:>9.2f}{t:>6}  dari sheet")

def tabel(judul, kolom):
    print(f"\n===== {judul} =====")
    print(f"{'Nama':<9}{'Jun':>8}")
    for n in SEMUA:
        x = data[n][kolom]
        teks = x if kolom == 2 else f"{x:.2f}"
        print(f"{n:<9}{teks:>8}")

def ranking(kolom, judul):
    urut = sorted(SEMUA, key=lambda n: -data[n][kolom])
    print(f"\n===== RANKING {judul} - Jun =====")
    print(f"{'Rank':>4}  {'Nama':<9}{'KPI':>9}{'Average':>9}{'Tier':>6}")
    for r, n in enumerate(urut, 1):
        k, a, t = data[n]
        print(f"{r:>4}  {n:<9}{k:>9.2f}{a:>9.2f}{t:>6}")

# ===== Tampilkan semuanya =====
tabel("KPI SEMUA OPERATOR", 0)
tabel("AVERAGE SEMUA OPERATOR", 1)
tabel("TIER DI SHEET", 2)

print("\n===== DETAIL PER OPERATOR =====")
for n in SEMUA:
    print()
    cek(n)

ranking(0, "KPI")
ranking(1, "AVERAGE")
