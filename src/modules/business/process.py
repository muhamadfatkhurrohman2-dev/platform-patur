DISCLAIMER = "Template, verifikasi sebelum kirim."
def process(user_msg: str, mem) -> dict:
    lower = user_msg.lower()
    if "wa" in lower or "whatsapp" in lower or "follow up" in lower:
        return "Follow-up WA: 'Halo, info?'"
    if "faktur" in lower or "invoice" in lower:
        return "Faktur: No 001, Tanggal, Total."
    if "rekap" in lower or "penjualan" in lower:
        return "Rekap: tanggal, nama, status."
    if "stok" in lower or "persediaan" in lower:
        return "Stok: Produk A: 25 pcs."
    return "Business Automation siap."
