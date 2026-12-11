DISCLAIMER = "Belum diverifikasi, cek sumber."
def process(user_msg: str, mem) -> dict:
    lower = user_msg.lower()
    if "banding" in lower or "compare" in lower:
        return "Tabel perbandingan: A vs B"
    if "visual" in lower or "grafik" in lower or "chart" in lower:
        return "Chart: ASCII"
    if "angka" in lower or "statistik" in lower:
        return "Statistik: Mean, Median, Std"
    if "literatur" in lower or "artikel" in lower or "paper" in lower:
        return "Literatur: judul, penulis, temuan"
    return "Research Analyst siap."
