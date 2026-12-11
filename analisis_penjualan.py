"""
Simple descriptive-statistics analysis in pure Python.

Coursework practice example — Data Science class, Universitas Battuta.
The dataset below is a small practice dataset created for this exercise
(monthly sales of a fictional small shop), not real company data.
"""

import csv
import io
import statistics

CSV_DATA = """bulan,penjualan_rp,pengunjung
Januari,4250000,310
Februari,3980000,295
Maret,4610000,340
April,5120000,388
Mei,4875000,361
Juni,5340000,402
Juli,5980000,455
Agustus,5715000,430
September,5230000,398
Oktober,5560000,415
November,6120000,468
Desember,7050000,540
"""


def load_rows():
    reader = csv.DictReader(io.StringIO(CSV_DATA))
    rows = []
    for row in reader:
        rows.append(
            {
                "bulan": row["bulan"],
                "penjualan": int(row["penjualan_rp"]),
                "pengunjung": int(row["pengunjung"]),
            }
        )
    return rows


def describe(values, label):
    print(f"{label}:")
    print(f"  total   : {sum(values):,}")
    print(f"  mean    : {statistics.mean(values):,.1f}")
    print(f"  median  : {statistics.median(values):,.1f}")
    print(f"  stdev   : {statistics.pstdev(values):,.1f}")
    print(f"  min     : {min(values):,}")
    print(f"  max     : {max(values):,}")


def bar_chart(rows, key, width=40):
    """Tiny text bar chart, scaled to the maximum value."""
    peak = max(r[key] for r in rows)
    for r in rows:
        bar = "#" * round(r[key] / peak * width)
        print(f"{r['bulan']:<10} {bar} {r[key]:,}")


def correlation(xs, ys):
    """Pearson correlation coefficient, computed manually."""
    mx, my = statistics.mean(xs), statistics.mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math_sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den


def math_sqrt(v):
    return v ** 0.5


if __name__ == "__main__":
    rows = load_rows()
    sales = [r["penjualan"] for r in rows]
    visitors = [r["pengunjung"] for r in rows]

    print("=== Statistik deskriptif (data latihan) ===")
    describe(sales, "Penjualan per bulan (Rp)")
    describe(visitors, "Pengunjung per bulan")

    best = max(rows, key=lambda r: r["penjualan"])
    print(f"\nBulan penjualan tertinggi: {best['bulan']} "
          f"(Rp{best['penjualan']:,}, {best['pengunjung']} pengunjung)")

    r = correlation(visitors, sales)
    print(f"Korelasi pengunjung vs penjualan: r = {r:.3f} "
          f"({'sangat kuat' if abs(r) > 0.8 else 'sedang'})")

    print("\n=== Grafik batang penjualan ===")
    bar_chart(rows, "penjualan")
