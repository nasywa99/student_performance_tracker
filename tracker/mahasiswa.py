class Mahasiswa:
    """Data mahasiswa: NIM, nama, kehadiran, dan penilaian."""

    def __init__(self, nim, nama):
        self._nim = nim
        self._nama = nama
        self._hadir_persen = 0.0
        self._penilaian = None

    @property
    def nim(self): return self._nim

    @property
    def nama(self): return self._nama

    @property
    def hadir_persen(self): return self._hadir_persen

    @hadir_persen.setter
    def hadir_persen(self, value):
        """Set persentase hadir (0-100)."""
        if not (0 <= value <= 100):
            raise ValueError("Persentase hadir harus antara 0-100")
        self._hadir_persen = value

    @property
    def penilaian(self): return self._penilaian

    @penilaian.setter
    def penilaian(self, value): self._penilaian = value
