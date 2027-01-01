from pathlib import Path
from .ui import clear,banner,heading,pause,ask,G
from .analytics import read_csv,tiktok,shopee,show

def main():
    while True:
        clear(); banner()
        print(f"""
{G}[01] Import & analisis laporan TikTok CSV
{G}[02] Import & analisis laporan Shopee CSV
{G}[03] Tampilkan lokasi template CSV
{G}[04] Panduan format CSV
{G}[00] Keluar
""")
        c=ask("RADENT V2 >>")
        try:
            if c in ("1","2"):
                heading("PILIH FILE LAPORAN")
                path=ask("Lokasi file CSV")
                rows=read_csv(path)
                platform="TikTok" if c=="1" else "Shopee"
                show(platform,tiktok(rows) if c=="1" else shopee(rows)); pause()
            elif c=="3":
                print("Template TikTok: data/templates/tiktok_template.csv")
                print("Template Shopee: data/templates/shopee_template.csv"); pause()
            elif c=="4":
                print("TikTok header: video_title,views,likes,comments,shares,fyp_views,product_clicks,orders,commission")
                print("Shopee header: product,clicks,orders,sales,commission")
                print("Kolom views FYP harus berasal dari analitik sumber traffic For You/FYP."); pause()
            elif c=="0": print("Sampai jumpa!"); break
            else: print("Pilihan tidak tersedia."); pause()
        except Exception as e:
            print("Gagal membaca laporan:",e); pause()
