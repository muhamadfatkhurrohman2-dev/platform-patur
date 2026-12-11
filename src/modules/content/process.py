DISCLAIMER = "Hasil kreatif, cek copyright."
def process(user_msg: str, mem) -> dict:
    lower = user_msg.lower()
    if "caption" in lower:
        return "Caption: ...#tips #belajar " + DISCLAIMER
    if "gambar" in lower or "image" in lower:
        return "Prompt gambar: ..."
    if "naskah" in lower or "script" in lower:
        return "Naskah: pendahuluan, isi, penutup."
    if "iklan" in lower:
        return "Iklan: Hemat 20%!"
    return "Content Generator siap."
