# RADENT MULTI TOOLS V2

Analyzer laporan affiliate TikTok dan Shopee berbasis Python untuk Termux. Input dilakukan manual melalui file CSV yang diekspor/diunduh sendiri. Aplikasi tidak login ke akun, tidak meminta password, dan tidak mengambil data privat otomatis.

## Instalasi Termux
```bash
pkg update
pkg install python git -y
git clone https://github.com/USERNAME/RADENT-MULTI-TOOLS-V2.git
cd RADENT-MULTI-TOOLS-V2
python main.py
```
Ganti USERNAME dan nama repository sesuai akun GitHub kamu.

## Mengakses file Download di Android
Jalankan sekali:
```bash
termux-setup-storage
```
Izinkan akses penyimpanan. Contoh path CSV: `/sdcard/Download/laporan.csv`.

## Format TikTok CSV
Satu baris per video. Header dikenali:
`views, likes, comments, shares, fyp_views, product_clicks, orders, commission`
Padanan Indonesia: `tayangan, suka, komentar, dibagikan, tayangan_fyp, klik_produk, pesanan, komisi`.
Contoh:
```csv
video_title,views,likes,comments,shares,fyp_views,product_clicks,orders,commission
Review A,10000,800,35,20,6000,120,8,45000
```
FYP rate = total fyp_views / total views x 100. Jika laporan tidak menyediakan fyp_views, hasil tidak dihitung dan ditampilkan sebagai Belum tersedia. Jangan menganggap seluruh views sebagai FYP.

## Format Shopee CSV
Header dikenali: `clicks, orders, sales, commission` (padanan: `klik, pesanan, nilai_penjualan, komisi`).
Contoh:
```csv
product,clicks,orders,sales,commission
Produk A,250,15,750000,52500
```

Engagement rate TikTok = (likes + comments + shares) / views x 100.
Konversi = orders / clicks x 100.
Nilai komisi/penjualan dijumlahkan dari semua baris. Hindari menggabungkan laporan periode yang tumpang tindih.

Laporan hasil disimpan sebagai JSON di folder `radent_output`. Format ekspor platform dapat berubah; sesuaikan header CSV dengan nama kolom di atas bila diperlukan. Skor bukan skor resmi TikTok/Shopee dan bukan prediksi viral atau jaminan penjualan.
