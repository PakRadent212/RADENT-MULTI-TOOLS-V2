import csv, json
from pathlib import Path
from datetime import datetime

def num(v):
    s=str(v or "").strip().replace(" ","")
    if not s: return 0.0
    if "," in s and "." in s:
        s=s.replace(".","").replace(",",".") if s.rfind(",")>s.rfind(".") else s.replace(",","")
    elif "," in s:
        tail=s.rsplit(",",1)[-1]
        s=s.replace(",",".") if len(tail)<=2 else s.replace(",","")
    try: return float(s)
    except ValueError: return 0.0

def get(row,*keys):
    d={str(k).strip().lower():v for k,v in row.items()}
    for k in keys:
        if k in d: return d[k]
    return ""

def read_csv(path):
    p=Path(path).expanduser()
    if not p.is_file(): raise FileNotFoundError(f"File tidak ditemukan: {p}")
    with p.open(encoding="utf-8-sig",newline="") as f:
        reader=csv.DictReader(f); rows=list(reader)
    if not rows: raise ValueError("CSV kosong atau tidak memiliki baris data.")
    return rows

def tiktok(rows):
    m=dict(videos=len(rows),views=0,likes=0,comments=0,shares=0,fyp_views=0,clicks=0,orders=0,commission=0)
    fyp_present=False
    for r in rows:
        m["views"]+=num(get(r,"views","video_views","tayangan"))
        m["likes"]+=num(get(r,"likes","suka"))
        m["comments"]+=num(get(r,"comments","komentar"))
        m["shares"]+=num(get(r,"shares","dibagikan"))
        fv=get(r,"fyp_views","for_you_views","tayangan_fyp")
        if str(fv).strip(): fyp_present=True
        m["fyp_views"]+=num(fv)
        m["clicks"]+=num(get(r,"product_clicks","clicks","klik_produk"))
        m["orders"]+=num(get(r,"orders","pesanan"))
        m["commission"]+=num(get(r,"commission","komisi"))
    m["engagement_rate"]=(m["likes"]+m["comments"]+m["shares"])/m["views"]*100 if m["views"] else None
    m["fyp_rate"]=m["fyp_views"]/m["views"]*100 if m["views"] and fyp_present else None
    m["click_rate"]=m["clicks"]/m["views"]*100 if m["views"] else None
    m["conversion_rate"]=m["orders"]/m["clicks"]*100 if m["clicks"] else None
    return m

def shopee(rows):
    m=dict(rows=len(rows),clicks=0,orders=0,sales=0,commission=0)
    for r in rows:
        m["clicks"]+=num(get(r,"clicks","klik"))
        m["orders"]+=num(get(r,"orders","pesanan","produk_terjual"))
        m["sales"]+=num(get(r,"sales","revenue","nilai_penjualan","penjualan"))
        m["commission"]+=num(get(r,"commission","komisi"))
    m["conversion_rate"]=m["orders"]/m["clicks"]*100 if m["clicks"] else None
    return m

def show(platform,m):
    print(f"\\n=== LAPORAN {platform.upper()} ===")
    labels={"videos":"Jumlah video","views":"Total views","likes":"Likes","comments":"Komentar","shares":"Share",
            "fyp_views":"Views FYP","clicks":"Klik","orders":"Pesanan","commission":"Komisi",
            "sales":"Nilai penjualan","rows":"Jumlah baris","engagement_rate":"Engagement rate (%)",
            "fyp_rate":"Persentase FYP (%)","click_rate":"Klik/views (%)","conversion_rate":"Konversi (%)"}
    for k,v in m.items():
        if v is None: out="Belum tersedia"
        elif isinstance(v,(int,float)): out=f"{v:,.2f}"
        else: out=str(v)
        print(f"{labels.get(k,k):22}: {out}")
    if platform=="TikTok" and m["fyp_rate"] is None:
        print("Catatan: CSV tidak memuat data views FYP; persentase tidak dapat dihitung.")
    out=Path("radent_output"); out.mkdir(exist_ok=True)
    target=out/f"{platform.lower()}_{datetime.now():%Y%m%d_%H%M%S}.json"
    target.write_text(json.dumps(m,indent=2,ensure_ascii=False),encoding="utf-8")
    print("Laporan tersimpan:",target.resolve())
