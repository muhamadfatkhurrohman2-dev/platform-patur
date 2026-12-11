DISCLAIMER = "Hasil otomatis; verifikasi sebelum kirim."
def process(user_msg: str, mem) -> dict:
    lower = user_msg.lower()
    if "email" in lower or "kirim email" in lower:
        return "Draft email: Kepada..., Subject..., Isi..."
    if "ringkas" in lower:
        return "Ringkasan: silakan lampirkan teks."
    if "jadwal" in lower:
        return "Jadwal: beri detail agenda, tanggal, waktu."
    return "Saya siap bantu: 1. Email 2. Laporan 3. Jadwal 4. Analisis"
