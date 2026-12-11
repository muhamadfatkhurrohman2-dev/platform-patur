from pathlib import Path
from typing import Optional, Dict, Any, List

class PDFChat:
    def __init__(self, max_pages: int = 100):
        self.max_pages = max_pages

    def extract_text(self, path: str) -> str:
        # For demo: read .txt files as fallback, or return placeholder
        if not Path(path).exists():
            return "ERROR: File " + path + " tidak ditemukan."
        ext = Path(path).suffix.lower()
        if ext == ".txt":
            return Path(path).read_text(encoding="utf-8", errors="ignore")
        if ext == ".pdf":
            return "INFO: File PDF terdeteksi. Install PyMuPDF (pip install pymupdf) untuk ekstraksi teks penuh. Mode demo: gunakan file .txt untuk testing."
        return "ERROR: Format tidak didukung. Gunakan .txt atau .pdf (dengan PyMuPDF)."

    def chat(self, query: str, path: str, history: Optional[List] = None) -> Dict[str, Any]:
        text = self.extract_text(path)
        if text.startswith("ERROR"):
            return {"error": text}
        if text.startswith("INFO"):
            return {"text": text + "\n\nTanya isi file .txt atau install pymupdf untuk PDF.", "pages_read": 0}
        summary = text[:3000] + "..." if len(text) > 3000 else text
        response = "Ringkasan file:\n" + summary + "\n\nAjukan pertanyaan spesifik."
        return {"text": response, "pages_read": len(text)//1000}

    def summary(self, path: str) -> Dict[str, Any]:
        text = self.extract_text(path)
        if text.startswith("ERROR"):
            return {"error": text}
        lines = [l for l in text.split("\n") if l.strip()]
        return {"title": lines[0][:80] if lines else "Tanpa judul", "paragraphs": len(lines), "chars": len(text)}
