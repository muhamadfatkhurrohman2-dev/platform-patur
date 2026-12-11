"""Tampilan web sederhana untuk AI Platform."""
import errno
import os
import pathlib
import secrets
import shutil
import sqlite3
import traceback

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

load_dotenv()

# Vercel hanya mengizinkan menulis di /tmp, jadi database SQLite dipindah ke sana.
# Isinya sementara: bisa hilang kapan saja.
if os.getenv("VERCEL") or os.getcwd().startswith("/var/task"):
    _connect = sqlite3.connect

    def _connect_in_tmp(database, *args, **kwargs):
        path = str(database)
        if path.endswith(".sqlite"):
            target = os.path.join("/tmp", os.path.basename(path))
            if os.path.exists(path) and not os.path.exists(target):
                shutil.copyfile(path, target)
            database = target
        return _connect(database, *args, **kwargs)

    sqlite3.connect = _connect_in_tmp

    _mkdir = pathlib.Path.mkdir

    def _mkdir_skip_readonly(self, *args, **kwargs):
        try:
            _mkdir(self, *args, **kwargs)
        except OSError as e:
            # Folder tidak bisa dibuat di Vercel; database sudah dipindah ke /tmp.
            if e.errno != errno.EROFS:
                raise

    pathlib.Path.mkdir = _mkdir_skip_readonly

app = FastAPI(title="AI Platform")

# Kalau kode di src gagal dimuat, website tetap menyala dan menampilkan penyebabnya.
agent = None
startup_error = ""
try:
    from src.router.dispatcher import RouterAgent

    agent = RouterAgent()
except Exception as e:
    traceback.print_exc()
    startup_error = f"{type(e).__name__}: {e}"

PAGE = """<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI Platform</title>
<style>
  body { font-family: sans-serif; max-width: 640px; margin: 24px auto; padding: 0 16px; }
  input, textarea, button { width: 100%; box-sizing: border-box; padding: 10px; margin-top: 8px; font-size: 16px; }
  pre { white-space: pre-wrap; background: #f2f2f2; color: #111; padding: 12px; }
</style>
</head>
<body>
<h1>AI Platform</h1>
<small>versi 3</small>
<input id="password" type="password" placeholder="Password">
<textarea id="message" rows="4" placeholder="Tulis pesan..."></textarea>
<button id="send">Kirim</button>
<pre id="answer"></pre>
<script>
const el = id => document.getElementById(id);
el("send").onclick = async () => {
  el("answer").textContent = "Memproses...";
  try {
    const res = await fetch("/chat", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({message: el("message").value, password: el("password").value})
    });
    const data = await res.json();
    el("answer").textContent = res.ok
      ? "[" + data.module + "] " + data.output + (data.disclaimer ? "\\n\\n" + data.disclaimer : "")
      : "Gagal: " + data.detail;
  } catch (e) {
    el("answer").textContent = "Terjadi error. Cek log di Vercel.";
  }
};
</script>
</body>
</html>"""


class ChatRequest(BaseModel):
    message: str
    password: str = ""


@app.get("/", response_class=HTMLResponse)
def home():
    return PAGE


@app.post("/chat")
def chat(req: ChatRequest):
    expected = os.getenv("APP_PASSWORD", "")
    if not expected or not secrets.compare_digest(req.password.encode(), expected.encode()):
        raise HTTPException(status_code=401, detail="Password salah atau APP_PASSWORD belum diisi.")
    if agent is None:
        raise HTTPException(status_code=500, detail=startup_error[:500])
    try:
        return agent.dispatch(req.message)
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"{type(e).__name__}: {e}"[:500])
