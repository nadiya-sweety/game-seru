# 🎀 Kitty & Kue Manis

Game kecil bertema pastel yang dibuat dengan **Python + pygame**. Jadilah Kitty, kucing berpita yang membawa keranjang, lalu tangkap kue, hati, dan bintang yang berjatuhan. Hati-hati, jangan sampai kena lemon asam! 🍋

| Menu | Gameplay |
|---|---|
| ![Menu](menu.png) | ![Gameplay](gameplay.png) |

## ✨ Fitur
- Karakter, kue, hati, bintang, dan lemon digambar langsung dengan kode, **tanpa file gambar eksternal**
- Level naik otomatis: makin tinggi skor, benda jatuh makin cepat dan makin sering
- Rekor tertinggi tersimpan otomatis
- Efek percikan, teks melayang, dan layar bergetar saat kena lemon
- Bisa dimainkan dengan keyboard atau mouse, mendukung layar penuh

## 🎮 Cara Bermain
Tangkap benda yang jatuh memakai keranjang Kitty:

| Benda | Efek |
|---|---|
| 🧁 Kue | +10 poin (kalau jatuh ke tanah, nyawa berkurang 1) |
| 💗 Hati | +25 poin dan nyawa bertambah (maksimal 5) |
| ⭐ Bintang | +50 poin |
| 🍋 Lemon asam | nyawa berkurang 1 |

Kamu mulai dengan 3 nyawa. Setiap kelipatan 150 poin, level naik. Permainan selesai saat nyawa habis.

### Kontrol
| Tombol | Fungsi |
|---|---|
| `←` `→` atau `A` `D` | Menggerakkan Kitty (mouse juga bisa) |
| `SPASI` / `ENTER` | Mulai atau main lagi |
| `P` | Jeda |
| `F` / `F11` | Layar penuh |
| `ESC` | Keluar dari layar penuh, kembali ke menu, atau keluar |

## 🚀 Cara Menjalankan
Butuh **Python 3.9+**.

```bash
# 1. Salin repository
git clone https://github.com/nadiya-sweety/kitty-kue-manis.git
cd kitty-kue-manis

# 2. Pasang pygame
pip install -r requirements.txt

# 3. Jalankan
python kitty_kue_manis.py
```

Kalau memakai Thonny: buka `kitty_kue_manis.py`, pasang `pygame` lewat **Tools → Manage packages**, lalu tekan **F5**.

## 🗂️ Struktur Proyek
```
.
├── kitty_kue_manis.py   # seluruh kode game
├── requirements.txt     # daftar library
├── menu.png             # tangkapan layar menu
├── gameplay.png         # tangkapan layar permainan
└── README.md
```

## 🧩 Cara Kerja Singkat
- `Game` menjalankan loop utama: membaca tombol, memperbarui objek, lalu menggambar ulang layar.
- `Pemain` adalah Kitty dan keranjangnya, `Item` adalah benda yang jatuh.
- Fungsi `gambar_kitty`, `gambar_kue`, `gambar_hati`, `gambar_bintang`, dan `gambar_lemon` menggambar semua tampilan dari bentuk dasar (lingkaran, poligon, garis).
- Gerak memakai `dt` (selisih waktu antar frame), jadi kecepatan permainan tetap sama di komputer yang berbeda.

## 💡 Ide Pengembangan
- Menambah suara dan musik latar
- Menambah karakter lain (kelinci, panda)
- Menambah power-up, misalnya magnet atau keranjang besar

## 👩‍💻 Pembuat
Dibuat oleh **Nadiyatul Anjaly** untuk bersenang-senang sambil belajar Python dan pygame. 🌸
