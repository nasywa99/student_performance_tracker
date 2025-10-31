"""
Main script untuk Student Performance Tracker.

Muat data mahasiswa dan nilai dari CSV, tampilkan rekap di console,
dan ekspor laporan ke Markdown, HTML, dan CSV.
"""

from tracker import RekapKelas
from utils import build_html_report, save_text, export_reports
import os

def main():
    """
    Jalankan program utama Student Performance Tracker:
    - Muat data CSV presensi dan nilai
    - Tampilkan rekap singkat di console
    - Ekspor laporan ke folder 'out'
    """
    # Buat instance RekapKelas
    rekap = RekapKelas()

    # Nama file CSV
    presensi_file = "data_presensi.csv"
    nilai_file = "data_nilai.csv"

    # Cek keberadaan file
    if not os.path.exists(presensi_file) or not os.path.exists(nilai_file):
        print("❌ File CSV tidak ditemukan. Pastikan data_presensi.csv dan data_nilai.csv ada.")
        return

    # Muat data dari CSV
    rekap.muat_data_csv(presensi_file, nilai_file)

    # Tampilkan rekap singkat di console
    print("📊 Rekap Mahasiswa:")
    for r in rekap.rekap():
        print(f"{r['nim']} | {r['nama']} | Kehadiran: {r['hadir']}% | "
              f"Nilai Akhir: {r['nilai_akhir']} | Predikat: {r['predikat']}")

    # Simpan semua laporan ke folder 'out'
    export_reports(rekap)

    print("✅ Proses selesai.")

if __name__ == "__main__":
    main()
