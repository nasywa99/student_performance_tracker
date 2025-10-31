from .mahasiswa import Mahasiswa
from .penilaian import Penilaian
import csv, os

class RekapKelas:
    """Kelola daftar mahasiswa, presensi, dan nilai."""

    def __init__(self):
        self.data = {}

    def tambah_mahasiswa(self, mhs):
        """Tambah mahasiswa baru."""
        self.data[mhs.nim] = {'mhs': mhs, 'nilai': None}

    def set_hadir(self, nim, persen):
        """Set persentase hadir mahasiswa."""
        if nim in self.data:
            self.data[nim]['mhs'].hadir_persen = persen

    def set_penilaian(self, nim, nilai):
        """Set nilai mahasiswa."""
        if nim not in self.data:
            raise ValueError(f"NIM {nim} belum terdaftar.")
        self.data[nim]['nilai'] = nilai

    def muat_data_csv(self, attendance_file, grades_file):
        """Muat data presensi & nilai dari CSV."""
        if not os.path.exists(attendance_file) or not os.path.exists(grades_file):
            raise FileNotFoundError("File CSV tidak ditemukan.")

        with open(attendance_file, encoding='utf-8') as f:
            att = list(csv.DictReader(f))
        with open(grades_file, encoding='utf-8') as f:
            grd = list(csv.DictReader(f))

        for a in att:
            nim, nama = a.get('nim'), a.get('nama')
            if nim and nama:
                m = Mahasiswa(nim, nama)
                m.hadir_persen = float(a.get('hadir', 0))
                self.tambah_mahasiswa(m)

        for g in grd:
            nim = g.get('nim')
            if nim in self.data:
                try:
                    n = Penilaian(float(g.get('quiz',0)), float(g.get('tugas',0)),
                                  float(g.get('uts',0)), float(g.get('uas',0)))
                    self.set_penilaian(nim, n)
                except ValueError:
                    print(f"Nilai tidak valid untuk NIM {nim}")

    def predikat(self, nilai):
        """Konversi angka ke huruf (A–E)."""
        if nilai >= 85: return "A"
        if nilai >= 75: return "B"
        if nilai >= 65: return "C"
        if nilai >= 50: return "D"
        return "E"

    def rekap(self):
        """List dict hasil rekap mahasiswa."""
        records = []
        for nim, v in self.data.items():
            m, n = v['mhs'], v['nilai']
            nilai_akhir = n.nilai_akhir() if n else 0
            records.append({
                "nim": m.nim,
                "nama": m.nama,
                "hadir": m.hadir_persen,
                "nilai_akhir": nilai_akhir,
                "predikat": self.predikat(nilai_akhir)
            })
        return records

    def filter_nilai_rendah(self, batas=70):
        """Mahasiswa dengan nilai akhir < batas."""
        return [r for r in self.rekap() if r["nilai_akhir"] < batas]

    def simpan_rekap_csv(self, nama_file="rekap.csv"):
        """Simpan rekap ke CSV."""
        records = self.rekap()
        with open(nama_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=["nim","nama","hadir","nilai_akhir","predikat"])
            writer.writeheader()
            writer.writerows(records)
        print(f"✅ Rekap berhasil disimpan ke {nama_file}")
