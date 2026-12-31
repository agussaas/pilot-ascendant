def baca(teks):
    """Format: NAMA AVERAGE TIER KPI_AUG KPI_SEP; ... (- = tidak ada, BARU = bulan pertama)"""
    hasil = {}
    for item in teks.split(";"):
        if item.strip():
            nama, a, t, aug, sep = item.split()
            a = float(a)
            if aug == "BARU":
                k = a
            elif aug != "-" and sep != "-":
                k = 3*a - float(aug) - float(sep)
            elif sep != "-":            # September bulan pertama
                k = 2*a - float(sep)
            else:
                k = None
            hasil[nama.upper()] = (None if k is None else round(k, 2), a, t)
    return hasil

# ===== Data Oktober (NT = No Tier, NTB = No Tier Baru) =====
data = baca("""SENJA 97.96 2 119.16 85.57; BOBBY 111.78 NTB 93.99 100.50; FARIS 83.48 NTB 76.18 82.95;
NAFIS 75.22 NTB BARU -; KALA 42.43 NT 49.58 77.70; ARSIF 73.62 NT 72.50 63.52;
ANDRE 61.85 NTB - 59.76; LUCKY 57.67 NTB - 60.67; JIBRIL 86.29 1 82.75 76.00;
HERI 82.95 NTB - 82.33; MAC 63.22 NTB 67.27 66.93; ANAS 103.67 3 96.45 88.90;
ZEMI 86.53 NTB BARU -; FAZA 85.87 1 95.72 67.73; RAINAL 94.99 2 - -;
ALTAF 93.61 2 93.84 88.23; AGUS 75.76 0 59.61 79.24; REVI 99.16 2 95.91 89.71;
AZWARY 65.08 NTB 48.77 59.62; MOSA 108.15 4 106.06 97.14; FAJAR 96.03 NTB BARU -;
INSAN 67.98 NTB BARU -; FEBRI 57.45 NTB BARU -; GHOFUR 69.39 NTB BARU -;
ALI 75.96 NTB BARU -; ALDO 55.47 NTB BARU -; DENIS 102.22 NTB BARU -""")

SEMUA = sorted(data)

def fmt(x):
    return "-" if x is None else f"{x:.2f}"

def keterangan(k):
    if k is None:
        return "KPI tidak bisa dihitung (data kurang)"
    return "hasil hitung" if 10 <= k <= 150 else "cek manual"

def cek(nama):
    n = nama.upper()
    if n not in data:
        print("Nama tidak ditemukan:", nama)
        return
    k, a, t = data[n]
    print(n)
    print(f"{'Bulan':<6}{'KPI':>9}{'Average':>9}{'Tier':>6}  Keterangan")
    print(f"{'Oct':<6}{fmt(k):>9}{a:>9.2f}{t:>6}  {keterangan(k)}")

def tabel(judul, kolom):
    print(f"\n===== {judul} =====")
    print(f"{'Nama':<9}{'Oct':>8}")
    for n in SEMUA:
        x = data[n][kolom]
        teks = x if kolom == 2 else fmt(x)
        print(f"{n:<9}{teks:>8}")

def ranking(kolom, judul):
    ada = [n for n in SEMUA if data[n][kolom] is not None]
    urut = sorted(ada, key=lambda n: -data[n][kolom])
    print(f"\n===== RANKING {judul} - Oct =====")
    print(f"{'Rank':>4}  {'Nama':<9}{'KPI':>9}{'Average':>9}{'Tier':>6}")
    for r, n in enumerate(urut, 1):
        k, a, t = data[n]
        cat = "  (cek manual)" if keterangan(k) == "cek manual" else ""
        print(f"{r:>4}  {n:<9}{fmt(k):>9}{a:>9.2f}{t:>6}{cat}")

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
