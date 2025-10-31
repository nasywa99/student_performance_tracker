from tracker import (
    Mahasiswa, Penilaian, RekapKelas,
    build_markdown_report, save_text, build_html_report
)
import os

def main():

    rekap = RekapKelas()

    while True:
        print("\n=== Student Performance Tracker ===")
        print("1) Muat data dari CSV")
        print("2) Tambah mahasiswa")
        print("3) Ubah presensi")
        print("4) Ubah nilai")
        print("5) Lihat rekap")
        print("6) Filter nilai < 70")
        print("7) Simpan laporan Markdown")
        print("8) Simpan laporan HTML")
        print("9) Simpan rekap ke CSV")
        print("10) Keluar")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            """Muat data mahasiswa dan nilai dari file CSV."""
            try:
                rekap.muat_data_csv("data/attendance.csv", "data/grades.csv")
                print("✅ Data CSV berhasil dimuat.")
            except FileNotFoundError:
                print("❌ File attendance.csv atau grades.csv tidak ditemukan.")
            except Exception as e:
                print(f"⚠️ Terjadi kesalahan: {e}")

        elif pilih == "2":
            """Tambah mahasiswa baru ke dalam daftar."""
            nim = input("Masukkan NIM: ")
            nama = input("Masukkan Nama: ")
            rekap.tambah_mahasiswa(Mahasiswa(nim, nama))
            print("✅ Mahasiswa ditambahkan.")

        elif pilih == "3":
            """Ubah persentase kehadiran mahasiswa tertentu."""
            nim = input("Masukkan NIM: ")
            if nim not in rekap.data:
                print("❌ NIM tidak ditemukan!")
                continue
            hadir = float(input("Masukkan persentase hadir (0-100): "))
            rekap.set_hadir(nim, hadir)
            print("✅ Presensi diperbarui.")

        elif pilih == "4":
            """Ubah nilai mahasiswa tertentu."""
            nim = input("Masukkan NIM: ")
            if nim not in rekap.data:
                print("❌ NIM tidak ditemukan!")
                continue
            quiz = float(input("Nilai Quiz: "))
            tugas = float(input("Nilai Tugas: "))
            uts = float(input("Nilai UTS: "))
            uas = float(input("Nilai UAS: "))
            rekap.set_penilaian(nim, Penilaian(quiz, tugas, uts, uas))
            print("✅ Nilai diperbarui.")

        elif pilih == "5":
            """Tampilkan rekap lengkap semua mahasiswa di console."""
            print("\n# Rekap Nilai Mahasiswa")
            print("==============================================")
            print("NIM\tNama\tHadir\tNilai Akhir\tPredikat")
            print("==============================================")
            for r in rekap.rekap():
                print(f"{r['nim']}\t{r['nama']}\t{r['hadir']}%\t{r['nilai_akhir']}\t{r['predikat']}")

        elif pilih == "6":
            """Tampilkan mahasiswa dengan nilai akhir < 70."""
            print("\n# Mahasiswa dengan Nilai < 70")
            print("==============================================")
            data_filter = [r for r in rekap.rekap() if r['nilai_akhir'] < 70]
            if not data_filter:
                print("Tidak ada mahasiswa dengan nilai < 70.")
            else:
                for r in data_filter:
                    print(f"{r['nim']}\t{r['nama']}\t{r['nilai_akhir']}\t({r['predikat']})")

        elif pilih == "7":
            """Simpan laporan rekap dalam format Markdown."""
            os.makedirs("out", exist_ok=True)
            records = rekap.rekap()
            md = build_markdown_report(records)
            save_text("out/report.md", md)
            print("✅ Laporan Markdown tersimpan di out/report.md")

        elif pilih == "8":
            """Simpan laporan rekap dalam format HTML."""
            os.makedirs("out", exist_ok=True)
            records = rekap.rekap()
            html = build_html_report(records)
            save_text("out/report.html", html)
            print("✅ Laporan HTML tersimpan di out/report.html")

        elif pilih == "9":
            """Simpan rekap nilai ke file CSV."""
            os.makedirs("out", exist_ok=True)
            rekap.simpan_rekap_csv("out/rekap.csv")
            print("✅ Rekap nilai tersimpan di out/rekap.csv")

        elif pilih == "10":
            """Keluar dari program."""
            print("👋 Terima kasih telah menggunakan Student Tracker!")
            break

        else:
            print("⚠️ Pilihan tidak valid!")

if __name__ == "__main__":
    main()
