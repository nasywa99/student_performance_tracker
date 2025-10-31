def build_html_report(records):
    """Buat laporan HTML dengan tampilan modern dan warna berdasarkan predikat."""
    warna = {
        "A": "#4CAF50",   # hijau
        "B": "#2196F3",   # biru
        "C": "#FFC107",   # kuning
        "D": "#FF9800",   # oranye
        "E": "#F44336"    # merah
    }

    html = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<title>Laporan Nilai Mahasiswa</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600&display=swap" rel="stylesheet">
<style>
body { 
    font-family: 'Poppins', sans-serif; 
    margin: 40px; 
    background: #f0f2f5; 
    color: #333;
}
h1 { 
    text-align: center; 
    color: #222; 
    margin-bottom: 30px;
}
table {
    width: 100%; 
    border-collapse: collapse; 
    box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    border-radius: 8px; 
    overflow: hidden;
}
th {
    background: linear-gradient(90deg, #4b6cb7, #182848); 
    color: white; 
    padding: 12px;
    text-transform: uppercase;
}
td {
    padding: 12px; 
    text-align: center; 
    border-bottom: 1px solid #ddd;
}
tr:hover { 
    background-color: #f1f1f1; 
    transition: 0.3s;
}
.predikat {
    color: white; 
    font-weight: 600; 
    border-radius: 4px;
    padding: 4px 8px;
    display: inline-block;
}
</style>
</head>
<body>
<h1>📘 Laporan Nilai Mahasiswa</h1>
<table>
<tr>
<th>NIM</th><th>Nama</th><th>Kehadiran (%)</th><th>Nilai Akhir</th><th>Predikat</th>
</tr>
"""
    for r in records:
        warna_bg = warna.get(r['predikat'], "#ccc")
        html += f"<tr>"
        html += f"<td>{r['nim']}</td><td>{r['nama']}</td><td>{r['hadir']}</td>"
        html += f"<td>{r['nilai_akhir']}</td>"
        html += f"<td><span class='predikat' style='background-color:{warna_bg};'>{r['predikat']}</span></td></tr>\n"

    html += "</table></body></html>"
    return html
