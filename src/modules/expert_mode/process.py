DISCLAIMER_HEALTH = "Bukan diagnosa, konsultasi dokter."
DISCLAIMER_LEGAL = "Bukan nasihat hukum, konsultasi ahli."
DISCLAIMER_FINANCE = "Bukan rekomendasi investasi."
DISCLAIMER_AGRI = "Informasi cuaca & hama - verifikasi BMKG/resmi."
DISCLAIMER_EDU = "Materi edukasi - sesuaikan dengan kurikulum."

def process(user_msg: str, mem) -> dict:
    lower = user_msg.lower()
    
    if "kesehatan" in lower or "medis" in lower or "gejala" in lower or "sakit" in lower or "demam" in lower or "batuk" in lower or "anemia" in lower or "penyakit" in lower or "dokter" in lower or "obat" in lower or "vitamin" in lower:
        return "Kesehatan: Edukasi umum gejala/penyakit. " + DISCLAIMER_HEALTH
    if "hukum" in lower or "kontrak" in lower or "perjanjian" in lower or "akta" in lower or "notaris" in lower or "gugatan" in lower or "advokat" in lower:
        return "Hukum: Rangkuman umum poin kontrak. " + DISCLAIMER_LEGAL
    if "keuangan" in lower or "investasi" in lower or "saham" in lower or "reksa" in lower or "budget" in lower or "anggaran" in lower or "tabungan" in lower or "asuransi" in lower or "pajak" in lower or "rensi" in lower:
        return "Keuangan: Perencanaan dasar & edukasi. " + DISCLAIMER_FINANCE
    if "pertanian" in lower or "tanam" in lower or "padi" in lower or "jagung" in lower or "hama" in lower or "pupuk" in lower or "irigasi" in lower or "panen" in lower or "cuaca" in lower or "bmkg" in lower:
        return "Pertanian: Info cuaca, hama, panen. " + DISCLAIMER_AGRI
    if "pendidikan" in lower or "belajar" in lower or "tutor" in lower or "matematika" in lower or "fisika" in lower or "kimia" in lower or "biologi" in lower or "bahasa" in lower or "sekolah" in lower or "skripsi" in lower:
        return "Pendidikan: Materi pembelajaran & tutor. " + DISCLAIMER_EDU
    
    return "Pilih bidang: kesehatan, hukum, keuangan, pertanian, pendidikan"
