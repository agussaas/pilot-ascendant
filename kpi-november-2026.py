def baca(teks):
    """Format: NAMA AVERAGE TIER KPI_SEP KPI_OKT; ... (- = tidak ada, BARU = bulan pertama)"""
    hasil = {}
    for item in teks.split(";"):
        if item.strip():
            nama, a, t, sep, okt = item.split()
            a = float(a)
            if sep == "BARU":
                k = a
            elif sep != "-":
                k = 3*a - float(sep) - float(okt)
            else:                        # Oktober bulan pertama
                k = 2*a - float(okt)
            hasil[nama.upper()] = (round(k, 2), a, t)
    return hasil

# ===== Data November (NT = No Tier, NTB = No Tier Baru) =====
data = baca("""MOSA 114.00 4 97.14 121.25; BOBBY 111.30 4 100.50 140.85; REVI 104.43 3 89.71 111.86;
HERI 97.10 NTB 82.33 83.57; FAJAR 110.56 NTB - 96.03; DENIS 103.12 NTB - 102.22;
FARIS 92.40 2 82.95 91.31; ANAS 95.32 2 88.90 125.66; ALI 98.10 NTB - 75.96;
ARSIF 79.93 0 63.52 84.84; KALA 86.85 NT 77.70 0.01; FAIRUZ 95.00 NTB BARU -;
FAZA 81.08 1 67.73 94.16; JIBRIL 82.96 1 76.00 100.12; AGUS 83.96 1 79.24 88.43;
REI 84.15 NTB BARU -; DAFFA 80.14 NTB BARU -; NAFIS 73.32 NT - 75.22;
INSAN 74.27 NTB - 67.98; AZWARY 63.43 NT 59.62 86.85; ANDRE 61.63 NTB 59.76 63.94;
SENJA 72.78 NT 85.57 89.15; ALTAF 73.78 NT 88.23 98.76; FEBRI 44.91 NTB - 57.45;
ADIB 36.03 NTB BARU -""")

SEMUA = sorted(data)

def keterangan(k):
    return "hasil hitung" if 10 <= k <= 150 else "cek manual"

def cek(nama):
    n = nama.upper()
    if n not in data:
        print("Nama tidak ditemukan:", nama)
        return
    k, a, t = data[n]
    print(n)
    print(f"{'Bulan':<6}{'KPI':>9}{'Average':>9}{'Tier':>6}  Keterangan")
    print(f"{'Nov':<6}{k:>9.2f}{a:>9.2f}{t:>6}  {keterangan(k)}")

def tabel(judul, kolom):
    print(f"\n===== {judul} =====")
    print(f"{'Nama':<9}{'Nov':>8}")
    for n in SEMUA:
        x = data[n][kolom]
        teks = x if kolom == 2 else f"{x:.2f}"
        print(f"{n:<9}{teks:>8}")

def ranking(kolom, judul):
    urut = sorted(SEMUA, key=lambda n: -data[n][kolom])
    print(f"\n===== RANKING {judul} - Nov =====")
    print(f"{'Rank':>4}  {'Nama':<9}{'KPI':>9}{'Average':>9}{'Tier':>6}")
    for r, n in enumerate(urut, 1):
        k, a, t = data[n]
        cat = "  (cek manual)" if keterangan(k) == "cek manual" else ""
        print(f"{r:>4}  {n:<9}{k:>9.2f}{a:>9.2f}{t:>6}{cat}")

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
