"""
Kitty & Kue Manis  -  game sederhana bertema girly (Python + pygame)

Tangkap kue, hati, dan bintang yang berjatuhan dengan keranjang Kitty.
Hindari lemon asam!

Kontrol:
    Panah KIRI/KANAN atau A/D  = gerak Kitty   (mouse juga bisa)
    SPASI / ENTER = mulai   P = jeda   F = layar penuh   ESC = kembali / keluar
"""
import math
import os
import random

import pygame

LEBAR, TINGGI = 720, 540
FPS = 60
FILE_SKOR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "skor_tertinggi.txt")

# ---- palet warna pastel ----
PUTIH = (255, 255, 255)
PINK = (255, 143, 177)
PINK_TUA = (240, 98, 146)
PINK_MUDA = (255, 205, 222)
UNGU = (186, 154, 230)
TEKS = (122, 52, 96)
COKELAT = (205, 140, 100)
MERAH = (235, 64, 90)
KUNING = (255, 226, 90)


def lerp(a, b, t):
    return a + (b - a) * t


def lerp_warna(c1, c2, t):
    return tuple(int(lerp(c1[i], c2[i], t)) for i in range(3))


def i(v):
    return int(round(v))


# ==========================================================================
#  Fungsi menggambar benda-benda lucu
# ==========================================================================
def gambar_hati(s, cx, cy, r, warna=PINK_TUA):
    pygame.draw.circle(s, warna, (i(cx - r * 0.5), i(cy - r * 0.3)), i(r * 0.58))
    pygame.draw.circle(s, warna, (i(cx + r * 0.5), i(cy - r * 0.3)), i(r * 0.58))
    pygame.draw.polygon(s, warna, [(cx - r * 1.04, cy - r * 0.05), (cx + r * 1.04, cy - r * 0.05), (cx, cy + r)])
    pygame.draw.circle(s, PUTIH, (i(cx - r * 0.6), i(cy - r * 0.4)), max(2, i(r * 0.14)))   # kilau


def gambar_bintang(s, cx, cy, r, warna=KUNING):
    titik = []
    for k in range(10):
        sudut = -math.pi / 2 + k * math.pi / 5
        rad = r if k % 2 == 0 else r * 0.46
        titik.append((cx + rad * math.cos(sudut), cy + rad * math.sin(sudut)))
    pygame.draw.polygon(s, warna, titik)
    pygame.draw.polygon(s, (255, 190, 60), titik, 2)


def gambar_kue(s, cx, cy, r):
    # wadah kue
    pygame.draw.polygon(s, COKELAT, [(cx - r * 0.8, cy), (cx + r * 0.8, cy), (cx + r * 0.55, cy + r), (cx - r * 0.55, cy + r)])
    for dx in (-0.4, 0, 0.4):
        pygame.draw.line(s, (180, 110, 80), (cx + r * dx, cy + 2), (cx + r * dx * 0.7, cy + r - 2), 2)
    # krim
    for dx, dy, rr in ((-0.45, -0.1, 0.55), (0.45, -0.1, 0.55), (0, -0.5, 0.65), (0, -0.9, 0.35)):
        pygame.draw.circle(s, (255, 182, 213), (i(cx + r * dx), i(cy + r * dy)), i(r * rr))
    # ceri dan taburan
    pygame.draw.circle(s, MERAH, (i(cx), i(cy - r * 1.25)), max(3, i(r * 0.22)))
    for dx, dy, w in ((-0.4, -0.35, KUNING), (0.35, -0.55, (130, 200, 255)), (0.1, -0.2, PUTIH), (-0.15, -0.75, UNGU)):
        pygame.draw.circle(s, w, (i(cx + r * dx), i(cy + r * dy)), max(2, i(r * 0.1)))


def gambar_lemon(s, cx, cy, r):
    pygame.draw.ellipse(s, (255, 236, 80), (i(cx - r), i(cy - r * 0.72), i(r * 2), i(r * 1.44)))
    pygame.draw.ellipse(s, (235, 200, 40), (i(cx - r), i(cy - r * 0.72), i(r * 2), i(r * 1.44)), 2)
    pygame.draw.ellipse(s, (110, 190, 90), (i(cx + r * 0.1), i(cy - r * 1.05), i(r * 0.8), i(r * 0.4)))   # daun
    pygame.draw.line(s, (90, 60, 40), (i(cx - r * 0.3), i(cy - r * 0.35)), (i(cx - r * 0.1), i(cy - r * 0.25)), 3)   # alis
    pygame.draw.line(s, (90, 60, 40), (i(cx + r * 0.3), i(cy - r * 0.35)), (i(cx + r * 0.1), i(cy - r * 0.25)), 3)
    pygame.draw.circle(s, (90, 60, 40), (i(cx - r * 0.3), i(cy - r * 0.05)), 2)
    pygame.draw.circle(s, (90, 60, 40), (i(cx + r * 0.3), i(cy - r * 0.05)), 2)
    pygame.draw.arc(s, (90, 60, 40), (i(cx - r * 0.25), i(cy + r * 0.12), i(r * 0.5), i(r * 0.35)), 0.3, 2.85, 2)  # cemberut


def gambar_kitty(s, x, y, goyang=0):
    """Kucing berpita yang mengintip dari keranjang. (x,y) = tengah atas keranjang."""
    hx, hy = x, y - 12 + goyang
    # telinga
    for sisi in (-1, 1):
        pygame.draw.polygon(s, (255, 226, 236), [(hx + sisi * 33, hy - 14), (hx + sisi * 28, hy - 52), (hx + sisi * 8, hy - 34)])
        pygame.draw.polygon(s, PINK, [(hx + sisi * 28, hy - 22), (hx + sisi * 25, hy - 43), (hx + sisi * 14, hy - 33)])
    # kepala
    pygame.draw.circle(s, (255, 236, 242), (hx, hy), 34)
    pygame.draw.circle(s, (240, 190, 210), (hx, hy), 34, 2)
    # mata, pipi, hidung, kumis
    for sisi in (-1, 1):
        pygame.draw.ellipse(s, (70, 40, 70), (hx + sisi * 13 - 5, hy - 14, 10, 14))
        pygame.draw.circle(s, PUTIH, (hx + sisi * 13 - 1, hy - 10), 2)
        pygame.draw.circle(s, (255, 170, 195), (hx + sisi * 23, hy + 2), 6)
        pygame.draw.line(s, (200, 150, 175), (hx + sisi * 28, hy - 2), (hx + sisi * 44, hy - 6), 2)
        pygame.draw.line(s, (200, 150, 175), (hx + sisi * 28, hy + 4), (hx + sisi * 44, hy + 6), 2)
    pygame.draw.circle(s, PINK_TUA, (hx, hy + 3), 3)
    pygame.draw.arc(s, (150, 90, 120), (hx - 9, hy + 3, 9, 8), math.pi, 2 * math.pi, 2)
    pygame.draw.arc(s, (150, 90, 120), (hx, hy + 3, 9, 8), math.pi, 2 * math.pi, 2)
    # pita
    px, py = hx + 26, hy - 38
    pygame.draw.polygon(s, PINK_TUA, [(px, py), (px - 17, py - 10), (px - 17, py + 10)])
    pygame.draw.polygon(s, PINK_TUA, [(px, py), (px + 17, py - 10), (px + 17, py + 10)])
    pygame.draw.circle(s, MERAH, (px, py), 5)
    # keranjang
    pygame.draw.polygon(s, (226, 176, 126), [(x - 56, y + 8), (x + 56, y + 8), (x + 42, y + 52), (x - 42, y + 52)])
    for k in range(-3, 4):
        pygame.draw.line(s, (200, 150, 100), (x + k * 15, y + 10), (x + k * 11, y + 50), 2)
    pygame.draw.line(s, (200, 150, 100), (x - 50, y + 30), (x + 50, y + 30), 2)
    pygame.draw.rect(s, PINK, (x - 62, y + 2, 124, 14), border_radius=7)
    pygame.draw.rect(s, PINK_TUA, (x - 62, y + 2, 124, 14), 2, border_radius=7)


def gambar_item(s, tipe, cx, cy, r):
    if tipe == "kue":
        gambar_kue(s, cx, cy - r * 0.3, r * 0.9)
    elif tipe == "hati":
        gambar_hati(s, cx, cy, r)
    elif tipe == "bintang":
        gambar_bintang(s, cx, cy, r * 1.1)
    else:
        gambar_lemon(s, cx, cy, r)


# ==========================================================================
#  Objek permainan
# ==========================================================================
class Item:
    def __init__(self, tipe, x, kecepatan):
        self.tipe, self.x0, self.y, self.v = tipe, x, -30.0, kecepatan
        self.r = 22
        self.fase = random.uniform(0, 6.28)
        self.x = x

    def update(self, dt, t):
        self.y += self.v * dt
        self.x = self.x0 + math.sin(t * 2 + self.fase) * 10      # bergoyang pelan

    def gambar(self, s):
        gambar_item(s, self.tipe, self.x, self.y, self.r)


class Pemain:
    LEBAR = 112

    def __init__(self):
        self.x = LEBAR / 2
        self.y = TINGGI - 72
        self.kecepatan = 500
        self.goyang = 0

    def update(self, dt, keys):
        arah = (keys[pygame.K_RIGHT] or keys[pygame.K_d]) - (keys[pygame.K_LEFT] or keys[pygame.K_a])
        self.x += arah * self.kecepatan * dt
        self.x = max(self.LEBAR / 2, min(LEBAR - self.LEBAR / 2, self.x))
        self.goyang = max(0, self.goyang - dt * 30)

    def rect(self):
        return pygame.Rect(i(self.x - self.LEBAR / 2), i(self.y), self.LEBAR, 40)

    def gambar(self, s):
        gambar_kitty(s, i(self.x), i(self.y), i(math.sin(self.goyang) * 3) if self.goyang else 0)


# ==========================================================================
#  Game
# ==========================================================================
class Game:
    def __init__(self):
        pygame.init()
        self.layar = pygame.display.set_mode((LEBAR, TINGGI), pygame.SCALED | pygame.RESIZABLE)
        pygame.display.set_caption("Kitty & Kue Manis")
        self.jam = pygame.time.Clock()
        self.fonts = {}
        self.latar = self.buat_latar()
        self.kilau = [(random.randint(10, LEBAR - 10), random.randint(10, TINGGI - 90), random.uniform(0, 6.28))
                      for _ in range(26)]
        self.rekor = self.baca_rekor()
        self.t = 0.0
        self.keadaan = "menu"
        self.penuh = False
        self.reset()

    # ---------- utilitas ----------
    def font(self, ukuran):
        if ukuran not in self.fonts:
            self.fonts[ukuran] = pygame.font.SysFont("comicsansms,segoeui,arial", ukuran, bold=True)
        return self.fonts[ukuran]

    def teks(self, kata, ukuran, warna, pos, tengah=True, bayangan=True):
        f = self.font(ukuran)
        if bayangan:
            b = f.render(kata, True, PUTIH)
            r = b.get_rect(center=(pos[0] + 2, pos[1] + 2)) if tengah else b.get_rect(topleft=(pos[0] + 2, pos[1] + 2))
            self.layar.blit(b, r)
        a = f.render(kata, True, warna)
        r = a.get_rect(center=pos) if tengah else a.get_rect(topleft=pos)
        self.layar.blit(a, r)

    def buat_latar(self):
        s = pygame.Surface((LEBAR, TINGGI))
        for y in range(TINGGI):
            s.fill(lerp_warna((255, 214, 232), (214, 196, 247), y / TINGGI), (0, y, LEBAR, 1))
        for cx, cy, sk in ((120, 90, 1.0), (430, 60, 1.3), (610, 150, 0.9)):    # awan
            for dx, dy, rr in ((-30, 6, 22), (0, -6, 30), (32, 4, 24), (58, 10, 16)):
                pygame.draw.circle(s, (255, 244, 250), (i(cx + dx * sk), i(cy + dy * sk)), i(rr * sk))
        pygame.draw.rect(s, (255, 190, 215), (0, TINGGI - 22, LEBAR, 22))         # tanah
        for x in range(0, LEBAR, 36):
            pygame.draw.circle(s, (255, 170, 200), (x + 18, TINGGI - 22), 18)
        return s

    def baca_rekor(self):
        try:
            with open(FILE_SKOR, "r") as f:
                return int(f.read().strip())
        except (OSError, ValueError):
            return 0

    def simpan_rekor(self):
        try:
            with open(FILE_SKOR, "w") as f:
                f.write(str(self.rekor))
        except OSError:
            pass

    # ---------- permainan ----------
    def reset(self):
        self.pemain = Pemain()
        self.items, self.partikel, self.melayang = [], [], []
        self.skor, self.nyawa, self.level = 0, 3, 1
        self.waktu_spawn = 0.0
        self.getar = 0.0
        self.rekor_baru = False

    def spawn(self):
        r = random.random()
        tipe = "kue" if r < 0.58 else "hati" if r < 0.70 else "bintang" if r < 0.80 else "lemon"
        kec = (150 + self.level * 24) * random.uniform(0.85, 1.2)
        self.items.append(Item(tipe, random.randint(40, LEBAR - 40), kec))

    def ledakan(self, x, y, warna, n=14):
        for _ in range(n):
            a = random.uniform(0, 6.28)
            v = random.uniform(60, 220)
            self.partikel.append([x, y, math.cos(a) * v, math.sin(a) * v - 60, random.uniform(0.4, 0.8), warna])

    def teks_melayang(self, x, y, kata, warna):
        self.melayang.append([x, y, kata, 0.9, warna])

    def tambah_skor(self, n):
        self.skor += n
        level_baru = 1 + self.skor // 150
        if level_baru > self.level:
            self.level = level_baru
            self.teks_melayang(LEBAR / 2, 200, f"Level {self.level}! ✿", PINK_TUA)

    def kurangi_nyawa(self):
        self.nyawa -= 1
        self.getar = 0.35
        if self.nyawa <= 0:
            self.keadaan = "selesai"
            if self.skor > self.rekor:
                self.rekor, self.rekor_baru = self.skor, True
                self.simpan_rekor()

    def update(self, dt):
        self.t += dt
        keys = pygame.key.get_pressed()
        self.pemain.update(dt, keys)

        self.waktu_spawn -= dt
        if self.waktu_spawn <= 0:
            self.spawn()
            self.waktu_spawn = max(0.4, 1.05 - self.level * 0.07)

        keranjang = self.pemain.rect()
        for it in self.items[:]:
            it.update(dt, self.t)
            tangkap = keranjang.collidepoint(it.x, it.y + it.r * 0.6) and it.y < keranjang.y + 28
            if tangkap:
                self.items.remove(it)
                self.pemain.goyang = 6
                if it.tipe == "kue":
                    self.tambah_skor(10)
                    self.teks_melayang(it.x, it.y, "+10", PINK_TUA)
                    self.ledakan(it.x, it.y, PINK)
                elif it.tipe == "hati":
                    self.tambah_skor(25)
                    self.nyawa = min(5, self.nyawa + 1)
                    self.teks_melayang(it.x, it.y, "+25 ♥", MERAH)
                    self.ledakan(it.x, it.y, MERAH)
                elif it.tipe == "bintang":
                    self.tambah_skor(50)
                    self.teks_melayang(it.x, it.y, "+50 ★", (230, 160, 20))
                    self.ledakan(it.x, it.y, KUNING, 20)
                else:
                    self.teks_melayang(it.x, it.y, "Asam!", (150, 150, 20))
                    self.ledakan(it.x, it.y, (230, 220, 90))
                    self.kurangi_nyawa()
            elif it.y - it.r > TINGGI - 20:
                self.items.remove(it)
                if it.tipe == "kue":                    # kue jatuh = nyawa berkurang
                    self.teks_melayang(it.x, TINGGI - 50, "Yah, jatuh~", TEKS)
                    self.kurangi_nyawa()

        for p in self.partikel[:]:
            p[0] += p[2] * dt
            p[1] += p[3] * dt
            p[3] += 400 * dt
            p[4] -= dt
            if p[4] <= 0:
                self.partikel.remove(p)
        for m in self.melayang[:]:
            m[1] -= 40 * dt
            m[3] -= dt
            if m[3] <= 0:
                self.melayang.remove(m)
        self.getar = max(0, self.getar - dt)

    # ---------- tampilan ----------
    def gambar_dunia(self, s):
        s.blit(self.latar, (0, 0))
        for x, y, f in self.kilau:                                        # bintang kelap-kelip
            k = 2 + 2 * (0.5 + 0.5 * math.sin(self.t * 3 + f))
            pygame.draw.line(s, PUTIH, (x - k, y), (x + k, y), 2)
            pygame.draw.line(s, PUTIH, (x, y - k), (x, y + k), 2)
        for it in self.items:
            it.gambar(s)
        if self.keadaan != "menu":
            self.pemain.gambar(s)
        for x, y, vx, vy, u, w in self.partikel:
            pygame.draw.circle(s, w, (i(x), i(y)), max(1, i(u * 7)))

    def hud(self):
        self.teks(f"Skor: {self.skor}", 28, TEKS, (16, 10), tengah=False)
        self.teks(f"Rekor: {self.rekor}", 20, UNGU, (16, 44), tengah=False)
        self.teks(f"Level {self.level}", 26, PINK_TUA, (LEBAR // 2, 26))
        for k in range(5):
            warna = MERAH if k < self.nyawa else (225, 205, 220)
            gambar_hati(self.layar, LEBAR - 28 - k * 34, 28, 13, warna)

    def gambar_menu(self):
        self.teks("Kitty & Kue Manis", 54, PINK_TUA, (LEBAR // 2, 78))
        gambar_kitty(self.layar, LEBAR // 2, 188, i(math.sin(self.t * 4) * 2))
        self.teks("Tangkap yang manis-manis, hindari yang asam!", 24, TEKS, (LEBAR // 2, 270))
        baris = [("kue", "+10 poin"), ("hati", "+25 & tambah nyawa"), ("bintang", "+50 poin"), ("lemon", "asam: nyawa berkurang")]
        for n, (tipe, ket) in enumerate(baris):
            y = 318 + n * 38
            gambar_item(self.layar, tipe, LEBAR // 2 - 140, y, 18)
            self.teks(ket, 22, TEKS, (LEBAR // 2 - 110, y - 12), tengah=False)
        if int(self.t * 2) % 2 == 0:
            self.teks("Tekan SPASI untuk mulai ♥", 28, PINK_TUA, (LEBAR // 2, 490))
        self.teks("← → / A D / mouse: gerak   P: jeda   F: layar penuh", 16, TEKS, (LEBAR // 2, 520), bayangan=False)

    def gambar_selesai(self):
        kaca = pygame.Surface((LEBAR, TINGGI), pygame.SRCALPHA)
        kaca.fill((255, 240, 248, 190))
        self.layar.blit(kaca, (0, 0))
        self.teks("Yah, nyawa habis!", 50, PINK_TUA, (LEBAR // 2, 140))
        self.teks(f"Skor kamu: {self.skor}", 36, TEKS, (LEBAR // 2, 215))
        if self.rekor_baru:
            self.teks("★ Rekor baru! Kamu hebat! ★", 28, (230, 150, 20), (LEBAR // 2, 270))
        else:
            self.teks(f"Rekor: {self.rekor}", 26, UNGU, (LEBAR // 2, 270))
        gambar_kitty(self.layar, LEBAR // 2, 370, 0)
        self.teks("SPASI: main lagi   |   ESC: menu", 24, TEKS, (LEBAR // 2, 480))

    def gambar(self):
        self.gambar_dunia(self.layar)
        if self.keadaan != "menu":
            self.hud()
        for x, y, kata, u, w in self.melayang:
            self.teks(kata, 26, w, (i(x), i(y)))
        if self.keadaan == "menu":
            self.gambar_menu()
        elif self.keadaan == "jeda":
            self.teks("Jeda ♪", 54, PINK_TUA, (LEBAR // 2, TINGGI // 2 - 20))
            self.teks("Tekan P untuk lanjut", 24, TEKS, (LEBAR // 2, TINGGI // 2 + 30))
        elif self.keadaan == "selesai":
            self.gambar_selesai()
        if self.getar > 0:                                               # efek getar saat kena lemon
            salinan = self.layar.copy()
            self.layar.fill(PINK_MUDA)
            self.layar.blit(salinan, (random.randint(-5, 5), random.randint(-4, 4)))

    # ---------- loop utama ----------
    def mulai_main(self):
        self.reset()
        self.keadaan = "main"

    def jalankan(self):
        jalan = True
        while jalan:
            dt = min(self.jam.tick(FPS) / 1000.0, 0.05)
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    jalan = False
                elif e.type == pygame.MOUSEMOTION and self.keadaan == "main":
                    self.pemain.x = max(Pemain.LEBAR / 2, min(LEBAR - Pemain.LEBAR / 2, e.pos[0]))
                elif e.type == pygame.KEYDOWN:
                    if e.key in (pygame.K_f, pygame.K_F11):
                        pygame.display.toggle_fullscreen()
                        self.penuh = not self.penuh
                    elif e.key == pygame.K_ESCAPE:
                        if self.penuh:
                            pygame.display.toggle_fullscreen()
                            self.penuh = False
                        elif self.keadaan == "menu":
                            jalan = False
                        else:
                            self.keadaan = "menu"
                    elif e.key in (pygame.K_SPACE, pygame.K_RETURN) and self.keadaan in ("menu", "selesai"):
                        self.mulai_main()
                    elif e.key == pygame.K_p and self.keadaan in ("main", "jeda"):
                        self.keadaan = "jeda" if self.keadaan == "main" else "main"
            if self.keadaan == "main":
                self.update(dt)
            else:
                self.t += dt
            self.gambar()
            pygame.display.flip()
        pygame.quit()


if __name__ == "__main__":
    Game().jalankan()
