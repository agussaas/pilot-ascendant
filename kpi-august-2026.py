def baca(teks):
    """Format: NAMA KPI AVERAGE TIER; ..."""
    hasil = {}
    for item in teks.split(";"):
        if item.strip():
            nama, k, a, t = item.split()
            hasil[nama.upper()] = (float(k), float(a), t)
    return hasil

# ===== Data Agustus (NT = No Tier, NTB = No Tier Baru) =====
data = baca("""SENJA 119.16 99.83 2; MOSA 106.06 91.52 2; SOFYAN 100.35 101.83 3; ANAS 96.45 95.16 2;
REVI 95.91 88.91 NTB; FAZA 95.72 84.52 1; SHOFA 95.16 87.88 1; BOBBY 93.99 93.83 NTB;
ALTAF 93.84 91.89 2; RIFQI 89.43 84.44 NTB; DEAN 83.42 80.70 1; RIZAL 82.81 80.54 NTB;
JIBRIL 82.75 87.57 1; NURUL 80.10 82.63 NT; FARIS 76.18 76.18 NTB; ARSIF 72.50 78.57 NTB;
GALANG 69.03 65.23 NT; MAC 67.27 41.70 NTB; AGUS 59.61 70.57 NTB; NABIL 56.02 56.02 NTB;
KALA 49.58 57.76 NT; AZWARY 48.77 48.77 NTB; OCIR 35.76 79.98 1""")

SEMUA = sorted(data)

def cek(nama):
    n = nama.upper()
    if n not in data:
        print("Nama tidak ditemukan:", nama)
        return
    k, a, t = data[n]
    print(n)
    print(f"{'Bulan':<6}{'KPI':>9}{'Average':>9}{'Tier':>6}  Keterangan")
    print(f"{'Aug':<6}{k:>9.2f}{a:>9.2f}{t:>6}  dari sheet")

def tabel(judul, kolom):
    print(f"\n===== {judul} =====")
    print(f"{'Nama':<9}{'Aug':>8}")
    for n in SEMUA:
        x = data[n][kolom]
        teks = x if kolom == 2 else f"{x:.2f}"
        print(f"{n:<9}{teks:>8}")

def ranking(kolom, judul):
    urut = sorted(SEMUA, key=lambda n: -data[n][kolom])
    print(f"\n===== RANKING {judul} - Aug =====")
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
