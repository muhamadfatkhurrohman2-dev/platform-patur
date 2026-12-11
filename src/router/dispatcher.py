import json
from typing import Dict, List, Any
from src.memory.memory_hub import MemoryHub
from src.services.ai_client import AIClient
from src.modules.agent_work import process as agent_process
from src.modules.expert_mode import process as expert_process
from src.modules.content import process as content_process
from src.modules.business import process as business_process
from src.modules.dev import process as dev_process
from src.modules.research import process as research_process

DISCLAIMERS = {
    "expert_mode": "[Disclaimer] Bukan diagnosis/nasihat hukum/rekomendasi investasi. Konsultasi ke ahli.",
    "health": "[Disclaimer] Bukan diagnosis. Kunjungi dokter.",
    "legal": "[Disclaimer] Bukan konsultasi hukum resmi.",
    "finance": "[Disclaimer] Bukan rekomendasi investasi.",
}

class RouterAgent:
    def __init__(self):
        self.client = AIClient()
        self.modules = {
            "agent_work": agent_process,
            "expert_mode": expert_process,
            "content": content_process,
            "business": business_process,
            "dev": dev_process,
            "research": research_process,
        }

    def _detect(self, user_msg: str) -> str:
        lower = user_msg.lower()
        # Expert mode keywords (check FIRST - most specific)
        if any(k in lower for k in ["kesehatan", "gejala", "medis", "klinik", "rumah sakit", "dokter", "penyakit", "obat", "vitamin", "anemia", "demam", "batuk", "sakit"]):
            return "expert_mode"
        if any(k in lower for k in ["hukum", "kontrak", "perjanjian", "akta", "notaris", "gugatan", "hakim", "advokat", "perdata", "pidana"]):
            return "expert_mode"
        if any(k in lower for k in ["keuangan", "investasi", "saham", "reksa dana", "budget", "anggaran", "tabungan", "asuransi", "pajak", "rensi"]):
            return "expert_mode"
        if any(k in lower for k in ["pertanian", "tanaman", "padi", "jagung", "hama", "pupuk", "irigasi", "panen", "cuaca", "bmkg"]):
            return "expert_mode"
        if any(k in lower for k in ["pendidikan", "belajar", "tutor", "matematika", "fisika", "kimia", "biologi", "bahasa", "sekolah", "universitas", "skripsi"]):
            return "expert_mode"
        # Content keywords
        if any(k in lower for k in ["caption", "instagram", "tiktok", "media sosial", "posting", "naskah", "script", "video", "iklan", "promosi", "copywriting", "konten", "gambar", "image", "logo", "desain"]):
            return "content"
        # Business keywords
        if any(k in lower for k in ["wa ", "whatsapp", "follow up", "follow-up", "faktur", "invoice", "rekap", "penjualan", "stok", "persediaan", "pengiriman", "logistik", "pelanggan", "customer", "transaksi"]):
            return "business"
        # Dev keywords
        if any(k in lower for k in ["koding", "code", "coding", "bug", "debug", "error", "python", "flask", "fastapi", "django", "javascript", "js", "react", "api", "script", "kode", "fungsi", "class", "library", "package", "pip", "npm", "docker", "git"]):
            return "dev"
        # Research keywords
        if any(k in lower for k in ["banding", "compare", "perbandingan", "riset", "research", "literatur", "paper", "jurnal", "studi", "analisis data", "statistik", "visualisasi", "grafik", "chart", "sumber", "referensi", "kutipan"]):
            return "research"
        # Agent work keywords (default for productivity tasks)
        if any(k in lower for k in ["email", "laporan", "analisa", "analisis", "tugas", "jadwal", "kalender", "rapat", "meeting", "ringkas", "summarize", "buat laporan", "buat email", "atur jadwal"]):
            return "agent_work"
        return "agent_work"

    def dispatch(self, user_msg: str, session_id: str = "default") -> Dict[str, Any]:
        mem = MemoryHub.load(session_id)
        intent = self._detect(user_msg)
        handler = self.modules.get(intent, agent_process)
        result = handler(user_msg, mem)
        MemoryHub.save(session_id, mem + [{"role": "user", "content": user_msg}, {"role": "assistant", "content": str(result)}])
        return {"module": intent, "output": result, "disclaimer": DISCLAIMERS.get(intent)}
