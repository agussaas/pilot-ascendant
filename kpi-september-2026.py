def baca(teks):
    """Format: NAMA KPI AVERAGE TIER; ..."""
    hasil = {}
    for item in teks.split(";"):
        if item.strip():
            nama, k, a, t = item.split()
            hasil[nama.upper()] = (float(k), float(a), t)
    return hasil

# ===== Data September (NT = No Tier, NTB = No Tier Baru) =====
data = baca("""SOFYAN 108.34 105.79 0; BOBBY 100.50 96.08 NTB; MOSA 97.14 101.38 3; REVI 89.71 94.03 2;
ANAS 88.90 95.94 2; ALTAF 88.23 93.45 2; SENJA 85.57 97.57 2; FARIS 82.95 79.56 NTB;
HERI 82.33 82.33 NTB; RIFQI 79.35 82.10 1; AGUS 79.24 74.64 0; KALA 77.70 70.11 1;
JIBRIL 76.00 83.70 1; SHOFA 74.92 85.18 NT; OCIR 72.90 75.02 1; FAZA 67.73 81.77 1;
MAC 66.93 54.37 NTB; PANDU 64.41 83.26 1; ARSIF 63.52 74.71 0; LUCKY 60.67 60.67 NTB;
ANDRE 59.76 59.76 NTB; AZWARY 59.62 54.20 NTB; NABIL 58.73 57.37 NTB; NANANG 57.88 62.13 NTB;
DEAN 57.41 71.80 NT; RIZAL 56.22 76.49 0; GALANG 52.74 59.05 NT""")

SEMUA = sorted(data)

def cek(nama):
    n = nama.upper()
    if n not in data:
        print("Nama tidak ditemukan:", nama)
        return
    k, a, t = data[n]
    print(n)
    print(f"{'Bulan':<6}{'KPI':>9}{'Average':>9}{'Tier':>6}  Keterangan")
    print(f"{'Sep':<6}{k:>9.2f}{a:>9.2f}{t:>6}  dari sheet")

def tabel(judul, kolom):
    print(f"\n===== {judul} =====")
    print(f"{'Nama':<9}{'Sep':>8}")
    for n in SEMUA:
        x = data[n][kolom]
        teks = x if kolom == 2 else f"{x:.2f}"
        print(f"{n:<9}{teks:>8}")

def ranking(kolom, judul):
    urut = sorted(SEMUA, key=lambda n: -data[n][kolom])
    print(f"\n===== RANKING {judul} - Sep =====")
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
