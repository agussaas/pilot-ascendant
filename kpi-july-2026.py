def baca(teks):
    """Format: NAMA KPI AVERAGE TIER; ..."""
    hasil = {}
    for item in teks.split(";"):
        if item.strip():
            nama, k, a, t = item.split()
            hasil[nama.upper()] = (float(k), float(a), t)
    return hasil

# ===== Data Juli (NT = No Tier, NTB = No Tier Baru) =====
data = baca("""OCIR 116.39 99.93 2; SOFYAN 108.67 99.50 2; NURUL 105.05 93.15 2; ANAS 102.48 92.22 2;
MOSA 100.94 88.26 NTB; ALTAF 98.29 85.85 NTB; REVI 96.46 85.41 NTB; BOBBY 93.75 93.75 NTB;
JIBRIL 92.36 85.50 1; ARSIF 88.10 75.20 NTB; SENJA 87.98 90.51 2; SHOFA 85.46 86.41 1;
AGUS 85.07 76.05 NTB; RUMI 83.23 83.23 1; KALA 83.06 83.06 1; FAZA 81.85 79.09 0;
RIFQI 77.53 77.62 NTB; DEAN 74.57 79.03 NTB; DAFIQ 74.26 75.82 0; MAC 28.91 28.91 NTB""")

SEMUA = sorted(data)

def cek(nama):
    n = nama.upper()
    if n not in data:
        print("Nama tidak ditemukan:", nama)
        return
    k, a, t = data[n]
    print(n)
    print(f"{'Bulan':<6}{'KPI':>9}{'Average':>9}{'Tier':>6}  Keterangan")
    print(f"{'Jul':<6}{k:>9.2f}{a:>9.2f}{t:>6}  dari sheet")

def tabel(judul, kolom):
    print(f"\n===== {judul} =====")
    print(f"{'Nama':<9}{'Jul':>8}")
    for n in SEMUA:
        x = data[n][kolom]
        teks = x if kolom == 2 else f"{x:.2f}"
        print(f"{n:<9}{teks:>8}")

def ranking(kolom, judul):
    urut = sorted(SEMUA, key=lambda n: -data[n][kolom])
    print(f"\n===== RANKING {judul} - Jul =====")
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
