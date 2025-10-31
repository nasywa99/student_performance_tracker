class Penilaian:
    """Nilai mahasiswa dan perhitungan nilai akhir."""

    def __init__(self, quiz=0, tugas=0, uts=0, uas=0):
        self.quiz = quiz
        self.tugas = tugas
        self.uts = uts
        self.uas = uas

    def _validasi(self, nilai):
        """Validasi nilai 0-100."""
        if not 0 <= nilai <= 100:
            raise ValueError("Nilai harus antara 0–100.")
        return nilai

    def nilai_akhir(self):
        """Hitung nilai akhir (15% quiz, 25% tugas, 25% UTS, 35% UAS)."""
        for n in [self.quiz, self.tugas, self.uts, self.uas]:
            self._validasi(n)
        return round(self.quiz*0.15 + self.tugas*0.25 + self.uts*0.25 + self.uas*0.35, 2)

    def __repr__(self):
        return f"<Penilaian q={self.quiz} t={self.tugas} uts={self.uts} uas={self.uas}>"
