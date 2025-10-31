# 🎓 Student Performance Tracker

Proyek mini berbasis Python untuk **mengelola data mahasiswa, penilaian, dan membuat laporan** dalam format Markdown maupun HTML.

## 🚀 Fitur Utama

- Kelas utama:
  - `Mahasiswa`
  - `Penilaian`
  - `RekapKelas`
- Validasi otomatis dengan `@property` dan `setter`.
- Menu interaktif di terminal (CLI sederhana).
- Ekspor laporan ke:
  - **Markdown (`out/report.md`)**
  - **HTML modern (`out/report.html`)**
- Dapat membaca data dari file CSV di folder `data/`.
- Filter mahasiswa dengan nilai di bawah 70.

---

## 📁 Struktur Folder

student_performance_tracker/
│
├── data/ # Contoh data CSV
├── out/ # Output laporan Markdown & HTML
├── core/
│ ├── mahasiswa.py
│ ├── penilaian.py
│ ├── rekap_kelas.py
│ ├── report.py
│ └── utils.py
├── app.py # Program utama (CLI)
├── requirements.txt
└── README.md

---

## ⚙️ Instalasi & Persiapan

1. **(Opsional)** Buat virtual environment:

- `python -m venv venv`

2. Aktifkan environment:

- `venv\Scripts\activate` #Windows
- `source venv/bin/activate` #Mac/Linux

3. Install dependencies (opsional):

- `pip install -r requirements.txt`

## ▶️ Cara Menjalankan Program

1. Jalankan aplikasi

- `python app.py`

2. Pilih menu di terminal dari 1-10

### Tips melihat report.html

1. Install extension `Live Server`
2. Klik kanan file `report.html`
3. Lalu pilih `Open with Live Server`

### Structure Csv

data/attendance.csv

````bash
nim,nama,hadir
230103145,lala,60.0
230103146,nasywa,90.0
230103147,awa,80.0

data/grades.csv

```bash
nim,quiz,tugas,uts,uas
230103145,60.0,50.0,60.0,70.0
230103146,90.0,80.0,70.0,90.0
230103147,80.0,80.0,80.0,80.0







````
