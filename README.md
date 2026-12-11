# AI Platform Terpadu

Platform AI 6-in-1: Asisten Kerja, Mode Ahli, Konten, Otomasi Bisnis, Dev Helper, Riset.

## Instalasi Cepat (Windows PowerShell)
`powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
notepad .env  # isi OPENAI_API_KEY
python main.py serve
`

## API
- POST /chat - kirim pesan, dapat hasil langsung
- GET /docs - dokumentasi OpenAPI
