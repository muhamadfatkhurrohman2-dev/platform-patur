DISCLAIMER = "Code contoh, uji dulu."
def process(user_msg: str, mem) -> dict:
    lower = user_msg.lower()
    if "flask" in lower or "api" in lower:
        return "from flask import Flask\napp=Flask(__name__)"
    if "fastapi" in lower:
        return "from fastapi import FastAPI\napp=FastAPI()"
    if "bug" in lower or "error" in lower:
        return "Debug: cek import, nama kolom."
    return "Dev Helper siap."
