import json
import asyncio
import urllib.request
import urllib.error
from src.settings import OPENAI_BASE_URL, OPENAI_API_KEY, MODEL_DEFAULT, MAX_TOKENS

LOCAL_TEMPLATES = {
    "agent_work": "[Offline] Draft email/laporan/jadwal siap. Isi detail manual.",
    "expert_mode": "[Offline] Edukasi umum. Bukan diagnosis. Konsultasi ke ahli.",
    "content": "[Offline] Caption/naskah/prompt gambar template. Edit sebelum pakai.",
    "business": "[Offline] Template WA/faktur/rekap. Salin dan sesuaikan data.",
    "dev": "[Offline] Contoh kode Python/Flask/FastAPI. Jalankan lokal dulu.",
    "research": "[Offline] Ringkasan/tabel/visualisasi placeholder. Verifikasi data.",
    "pdf_chat": "[Offline] PDF terbaca. Tanya isi manual via CLI."
}

class AIClient:
    def __init__(self, model=MODEL_DEFAULT):
        self.base = OPENAI_BASE_URL.rstrip("/") if OPENAI_BASE_URL else ""
        self.key = OPENAI_API_KEY
        self.model = model
        self.offline = not (self.key and self.key != "YOUR_API_KEY_HERE" and self.base)
        if self.offline:
            print("[Offline] Mode aktif - respons dari template lokal")

    async def chat(self, messages, max_tokens=MAX_TOKENS):
        if self.offline:
            last = messages[-1]["content"].lower() if messages else ""
            for module, tmpl in LOCAL_TEMPLATES.items():
                if module in last or any(k in last for k in module.split("_")):
                    return {"choices": [{"message": {"content": tmpl}}]}
            return {"choices": [{"message": {"content": "[Offline] Modul tidak dikenali. Gunakan: email, kesehatan, konten, bisnis, kode, riset, pdf."}}]}

        headers = {"Authorization": f"Bearer {self.key}", "Content-Type": "application/json"}
        payload = {"model": self.model, "messages": messages, "max_tokens": max_tokens, "temperature": 0.7}
        loop = asyncio.get_event_loop()
        try:
            with urllib.request.urlopen(urllib.request.Request(f"{self.base}/chat/completions",
                data=json.dumps(payload).encode(), headers=headers, method="POST"), timeout=30) as resp:
                return json.loads(resp.read().decode())
        except urllib.error.HTTPError as e:
            body = e.read().decode()
            raise RuntimeError(f"API Error {e.code}: {body}")
