# -*- coding: utf-8 -*-
"""Genera las dos figuras del documento: mapa de suenos (estilo dibujado a mano)
y escena del encuentro comunitario (3 paneles ilustrados)."""
import math
import random
from PIL import Image, ImageDraw, ImageFont

F = "C:/Windows/Fonts/"
ARIAL = F + "arial.ttf"
ARIAL_B = F + "arialbd.ttf"
COMIC = F + "comic.ttf"

INK = (58, 46, 32)        # trazo principal
PAPER = (247, 240, 219)   # papel
PAPER2 = (238, 226, 196)

def font(path, size):
    return ImageFont.truetype(path, size)

def wobble_points(cx, cy, rx, ry, n=26, jitter=3.0, seed=1):
    rnd = random.Random(seed)
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        jx = rnd.uniform(-jitter, jitter)
        jy = rnd.uniform(-jitter, jitter)
        pts.append((cx + (rx + jx) * math.cos(a), cy + (ry + jy) * math.sin(a)))
    return pts

def wobbly_ellipse(d, box, fill=None, outline=INK, width=4, seed=1, jitter=2.5):
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
    pts = wobble_points(cx, cy, rx, ry, seed=seed, jitter=jitter)
    d.polygon(pts, fill=fill)
    d.line(pts + [pts[0]], fill=outline, width=width, joint="curve")

def wobbly_rect(d, box, fill=None, outline=INK, width=4, seed=2, jitter=2.0):
    x0, y0, x1, y1 = box
    pts = []
    rnd = random.Random(seed)
    corners = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    steps = 7
    for (ax, ay), (bx, by) in zip(corners, corners[1:] + corners[:1]):
        for i in range(steps):
            t = i / steps
            pts.append((ax + (bx - ax) * t + rnd.uniform(-jitter, jitter),
                        ay + (by - ay) * t + rnd.uniform(-jitter, jitter)))
    d.polygon(pts, fill=fill)
    d.line(pts + [pts[0]], fill=outline, width=width, joint="curve")

def wobbly_line(d, pts, fill=INK, width=4, seed=3):
    rnd = random.Random(seed)
    jpts = [(x + rnd.uniform(-2, 2), y + rnd.uniform(-2, 2)) for x, y in pts]
    d.line(jpts, fill=fill, width=width, joint="curve")

def label(d, xy, text, fnt, fill=INK, anchor="mm", rotate=0):
    # texto "a mano": dibuja en capa propia y rota un poco
    tmp = Image.new("RGBA", (900, 160), (0, 0, 0, 0))
    td = ImageDraw.Draw(tmp)
    td.text((450, 80), text, font=fnt, fill=fill + (255,), anchor="mm")
    tmp = tmp.rotate(rotate, resample=Image.BICUBIC, center=(450, 80))
    canvas.paste(tmp, (int(xy[0] - 450), int(xy[1] - 80)), tmp)

def make_fig1(path):
    global canvas
    W, H = 1240, 860
    canvas = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(canvas)

    # borde "dibujado"
    d.rectangle([14, 14, W - 14, H - 14], outline=(150, 128, 88), width=3)

    # titulo
    d.text((W / 2, 58), "MAPA DE SUEÑOS", font=font(ARIAL_B, 52), fill=(74, 56, 30), anchor="mm")
    d.text((W / 2, 108), "Vereda La Esperanza · Facatativá, Cundinamarca", font=font(COMIC, 30), fill=(107, 86, 54), anchor="mm")
    d.text((W / 2, 142), "Encuentro comunitario · 14 de noviembre de 2026", font=font(COMIC, 26), fill=(120, 100, 66), anchor="mm")

    # ---- territorio (mancha central-izquierda) ----
    terr = (90, 190, 800, 800)
    wobbly_ellipse(d, terr, fill=PAPER2, outline=(138, 110, 66), width=6, seed=11, jitter=8)
    # camino principal
    wobbly_line(d, [(120, 640), (260, 560), (420, 590), (560, 520), (720, 560)], fill=(160, 120, 60), width=5, seed=4)
    wobbly_line(d, [(300, 230), (330, 380), (300, 520)], fill=(160, 120, 60), width=4, seed=5)
    wobbly_line(d, [(520, 240), (500, 400), (540, 560)], fill=(160, 120, 60), width=4, seed=6)

    # quebrada inferior
    qpts = []
    for x in range(130, 780, 14):
        qpts.append((x, 730 + 18 * math.sin(x / 34)))
    for x in range(780, 130, -14):
        qpts.append((x, 752 + 18 * math.sin(x / 34)))
    d.polygon(qpts, fill=(150, 196, 220))
    d.line(qpts + [qpts[0]], fill=(70, 120, 160), width=4)
    label(d, (455, 742), "Quebrada El Cedro", font(ARIAL_B, 24), fill=(50, 90, 130), rotate=-2)

    # casas
    def house(cx, cy, s=1.0, seed=0):
        wobbly_rect(d, (cx - 34*s, cy - 6*s, cx + 34*s, cy + 34*s), fill=(238, 205, 150), outline=INK, width=4, seed=seed)
        roof = [(cx - 44*s, cy - 4*s), (cx, cy - 44*s), (cx + 44*s, cy - 4*s)]
        d.polygon(roof, fill=(176, 84, 60), outline=INK)
        d.rectangle([cx - 9*s, cy + 12*s, cx + 9*s, cy + 34*s], fill=(120, 84, 50))

    house(210, 380, 1.0, seed=21); house(350, 470, 0.85, seed=22)
    house(600, 350, 0.9, seed=23); house(690, 470, 0.8, seed=24)
    house(300, 620, 0.75, seed=25)

    # escuela
    wobbly_rect(d, (470, 300, 640, 420), fill=(214, 230, 240), outline=INK, width=5, seed=26)
    d.polygon([(455, 305), (555, 235), (655, 305)], fill=(90, 120, 160), outline=INK)
    d.rectangle([540, 350, 570, 420], fill=(90, 120, 160))
    label(d, (555, 470), "Escuela rural", font(COMIC, 24), fill=(60, 80, 110), rotate=-1)

    # casa comunal (JAC)
    wobbly_rect(d, (120, 180, 300, 300), fill=(240, 214, 160), outline=INK, width=5, seed=27)
    d.polygon([(105, 185), (210, 110), (315, 185)], fill=(140, 90, 60), outline=INK)
    for cx in (140, 180, 240, 275):
        d.rectangle([cx, 215, cx + 12, 300], fill=(120, 84, 50))
    # bandera
    d.line([(210, 110), (210, 55)], fill=INK, width=4)
    d.polygon([(210, 55), (255, 66), (210, 78)], fill=(200, 60, 50))
    label(d, (210, 335), "Casa Comunal / JAC", font(COMIC, 24), fill=(110, 70, 40), rotate=1)

    # tiendas + wifi
    wobbly_rect(d, (660, 560, 780, 650), fill=(235, 215, 170), outline=INK, width=4, seed=28)
    wobbly_rect(d, (700, 510, 800, 580), fill=(225, 200, 150), outline=INK, width=4, seed=29)
    for i, r in enumerate((16, 28, 40)):
        d.arc([735 - r, 540 - r, 735 + r, 540 + r], 300, 240, fill=(60, 130, 190), width=5)
    label(d, (740, 690), "Tiendas / punto wifi", font(COMIC, 22), fill=(60, 90, 120), rotate=-2)

    # arboles
    def tree(cx, cy, s=1.0, seed=0):
        d.line([(cx, cy), (cx, cy + 34*s)], fill=(110, 75, 40), width=6)
        wobbly_ellipse(d, (cx - 30*s, cy - 45*s, cx + 30*s, cy + 5*s), fill=(110, 160, 80), outline=(60, 110, 50), width=4, seed=seed, jitter=5)
    tree(170, 520, 1.1, 31); tree(640, 640, 0.9, 32); tree(560, 240, 0.8, 33)

    # ---- panel SUENOS ----
    px0, py0 = 850, 200
    wobbly_rect(d, (px0, py0, px0 + 350, py0 + 560), fill=(255, 252, 240), outline=(150, 128, 88), width=5, seed=41)
    d.text((px0 + 175, py0 + 52), "SUEÑOS", font=font(ARIAL_B, 40), fill=(170, 60, 50), anchor="mm")
    d.text((px0 + 175, py0 + 96), "a 10 años", font=font(ARIAL_B, 40), fill=(170, 60, 50), anchor="mm")
    suenos = [
        "Punto de acceso con\nformación permanente",
        "Biblioteca digital con\nacompañamiento para\nadultos mayores",
        "Jóvenes que se quedan\ny emprenden en la vereda",
        "Ventas por redes\nsociales",
    ]
    y = py0 + 150
    cols = [(190, 80, 60), (60, 120, 170), (60, 140, 80), (140, 100, 160)]
    for i, s in enumerate(suenos):
        cx, cy = px0 + 60, y + 10
        d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=cols[i], outline=INK)
        d.text((px0 + 95, y), s, font=font(COMIC, 25), fill=INK, spacing=6)
        # calcular alto real del texto
        tmp = Image.new("RGB", (1, 1))
        td = ImageDraw.Draw(tmp)
        bb = td.multiline_textbbox((0, 0), s, font=font(COMIC, 25), spacing=6)
        y += (bb[3] - bb[1]) + 26

    # nube decorativa
    for (cx, cy, r) in [(110, 640, 26), (160, 628, 34), (215, 640, 26), (140, 660, 30)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=(170, 140, 90), width=3)
    label(d, (180, 690), "soñar en comunidad", font(COMIC, 22), fill=(120, 100, 66), rotate=2)

    # escala/leyenda
    label(d, (400, 815), "Dibujado colectivamente con marcadores y recortes · sesión de 2 horas", font(COMIC, 22), fill=(110, 92, 62), rotate=-1)

    canvas.save(path)
    print("fig1 ->", path)

def person(d, cx, cy, s, skin, shirt, seed=0, pose="sit"):
    # cabeza + cuerpo; pose 'sit' (en mesa) o 'stand'
    wobbly_ellipse(d, (cx - 16*s, cy - 46*s, cx + 16*s, cy - 14*s), fill=skin, outline=INK, width=3, seed=seed, jitter=1.5)
    # pelo
    d.pieslice([cx - 16*s, cy - 50*s, cx + 16*s, cy - 20*s], 180, 360, fill=(60, 40, 25))
    if pose == "sit":
        wobbly_rect(d, (cx - 20*s, cy - 12*s, cx + 20*s, cy + 26*s), fill=shirt, outline=INK, width=3, seed=seed+1)
    else:
        wobbly_rect(d, (cx - 18*s, cy - 10*s, cx + 18*s, cy + 30*s), fill=shirt, outline=INK, width=3, seed=seed+1)
        wobbly_line(d, [(cx - 14*s, cy + 30*s), (cx - 16*s, cy + 52*s)], fill=INK, width=6)
        wobbly_line(d, [(cx + 14*s, cy + 30*s), (cx + 16*s, cy + 52*s)], fill=INK, width=6)

SKINS = [(222, 184, 140), (198, 152, 108), (240, 210, 170), (170, 120, 80), (230, 195, 155)]
SHIRTS = [(190, 80, 70), (80, 120, 170), (90, 150, 90), (200, 160, 70), (140, 90, 160)]

def make_fig2(path):
    W, H = 1240, 420
    img = Image.new("RGB", (W, H), (240, 228, 200))
    d = ImageDraw.Draw(img)
    panel_w = 400
    titles = ["1 · Participación", "2 · Elaboración del mapa", "3 · Socialización"]
    for p in range(3):
        x0 = p * (panel_w + 20) + 10
        # panel bg
        d.rectangle([x0, 20, x0 + panel_w, H - 30], fill=(246, 236, 210), outline=(150, 128, 88), width=3)
        # piso
        d.rectangle([x0, H - 120, x0 + panel_w, H - 30], fill=(216, 190, 150))
        d.line([(x0, H - 120), (x0 + panel_w, H - 120)], fill=(160, 130, 90), width=3)
        d.text((x0 + panel_w / 2, 48), titles[p], font=font(ARIAL_B, 26), fill=(110, 84, 50), anchor="mm")
        cx = x0 + panel_w / 2

        if p == 0:
            # mesa con papel grande y gente alrededor
            d.rectangle([cx - 120, 210, cx + 120, 240], fill=(150, 105, 60), outline=INK, width=3)
            d.rectangle([cx - 105, 240, cx - 85, 300], fill=(120, 84, 50))
            d.rectangle([cx + 85, 240, cx + 105, 300], fill=(120, 84, 50))
            paper = [cx - 105, 180, cx + 105, 212]
            d.rectangle(paper, fill=(255, 255, 250), outline=INK, width=3)
            # dibujos en el papel
            d.line([(cx - 90, 200), (cx - 40, 195), (cx + 10, 205), (cx + 60, 196)], fill=(90, 130, 190), width=3)
            for hx in (cx - 60, cx, cx + 55):
                d.rectangle([hx - 8, 190, hx + 8, 206], fill=(230, 140, 60), outline=INK)
            # personas sentadas/estantes
            person(d, cx - 165, 250, 0.9, SKINS[0], SHIRTS[0], seed=50)
            person(d, cx - 80, 285, 0.9, SKINS[1], SHIRTS[1], seed=51, pose="sit")
            person(d, cx + 80, 285, 0.9, SKINS[2], SHIRTS[2], seed=52, pose="sit")
            person(d, cx + 165, 250, 0.9, SKINS[3], SHIRTS[3], seed=53)
            # una persona de pie con marcador
            person(d, cx + 140, 160, 0.95, SKINS[4], SHIRTS[4], seed=54)
            wobbly_line(d, [(cx + 158, 190), (cx + 172, 172)], fill=(220, 60, 50), width=6)
            d.text((cx, 315), "acuerdos y consentimiento", font=font(COMIC, 22), fill=(110, 90, 60), anchor="mm")

        elif p == 1:
            # plano cercano: mapa en la mesa, manos con marcadores
            d.rectangle([cx - 160, 190, cx + 160, 215], fill=(150, 105, 60), outline=INK, width=3)
            d.rectangle([cx - 150, 215, cx - 132, 270], fill=(120, 84, 50))
            d.rectangle([cx + 132, 215, cx + 150, 270], fill=(120, 84, 50))
            # papel grande con mapa
            d.rectangle([cx - 140, 100, cx + 140, 192], fill=(255, 255, 250), outline=INK, width=4)
            # rio
            d.line([(cx - 130, 160), (cx - 70, 150), (cx - 10, 162), (cx + 50, 152), (cx + 130, 160)], fill=(90, 140, 190), width=5)
            # casas y etiquetas
            for hx, hy in [(cx - 100, 125), (cx - 20, 120), (cx + 60, 128), (cx + 105, 118)]:
                d.rectangle([hx - 10, hy - 6, hx + 10, hy + 8], fill=(230, 180, 120), outline=INK)
                d.polygon([(hx - 13, hy - 5), (hx, hy - 18), (hx + 13, hy - 5)], fill=(170, 90, 60), outline=INK)
            d.text((cx - 60, 138), "escuela", font=font(COMIC, 18), fill=(70, 110, 150))
            d.text((cx + 80, 142), "tiendas", font=font(COMIC, 18), fill=(70, 110, 150))
            # manos con marcadores
            for hx, col in [(cx - 80, (220, 60, 50)), (cx + 40, (60, 120, 190))]:
                d.ellipse([hx - 22, 205, hx + 12, 245], fill=SKINS[1], outline=INK, width=3)
                wobbly_line(d, [(hx + 8, 215), (hx + 30, 200)], fill=col, width=7)
            d.text((cx, 315), "pasado · presente · futuro", font=font(COMIC, 22), fill=(110, 90, 60), anchor="mm")

        else:
            # grupo de pie frente a un mural con el mapa
            d.rectangle([cx - 150, 80, cx + 150, 190], fill=(255, 252, 240), outline=INK, width=4)
            d.line([(cx - 135, 150), (cx - 80, 142), (cx - 30, 152), (cx + 30, 144), (cx + 80, 152), (cx + 135, 146)], fill=(90, 140, 190), width=4)
            for hx, hy in [(cx - 100, 110), (cx - 10, 106), (cx + 90, 112)]:
                d.rectangle([hx - 9, hy - 5, hx + 9, hy + 7], fill=(230, 180, 120), outline=INK)
                d.polygon([(hx - 12, hy - 4), (hx, hy - 15), (hx + 12, hy - 4)], fill=(170, 90, 60), outline=INK)
            d.text((cx, 172), "SUEÑOS 2036", font=font(ARIAL_B, 20), fill=(170, 60, 50), anchor="mm")
            # personas de pie en arco
            person(d, cx - 140, 265, 0.95, SKINS[0], SHIRTS[0], seed=60)
            person(d, cx - 60, 275, 0.95, SKINS[2], SHIRTS[2], seed=61)
            person(d, cx + 20, 275, 0.95, SKINS[4], SHIRTS[4], seed=62)
            person(d, cx + 110, 260, 1.0, SKINS[3], SHIRTS[3], seed=63)
            # la lideresa señala el mural
            wobbly_line(d, [(cx + 128, 225), (cx + 95, 185)], fill=INK, width=7)
            # globo
            d.ellipse([cx - 230, 90, cx - 90, 160], fill=(255, 255, 255), outline=INK, width=3)
            d.polygon([(cx - 105, 155), (cx - 118, 178), (cx - 88, 158)], fill=(255, 255, 255), outline=INK)
            d.text((cx - 160, 125), "¡Así sueña\nnuestra vereda!", font=font(COMIC, 20), fill=INK, anchor="mm")
            d.text((cx, 315), "acuerdos y compromiso", font=font(COMIC, 22), fill=(110, 90, 60), anchor="mm")

    img.save(path)
    print("fig2 ->", path)

if __name__ == "__main__":
    import os
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figs")
    os.makedirs(out, exist_ok=True)
    make_fig1(os.path.join(out, "fig1_mapa_suenos.png"))
    make_fig2(os.path.join(out, "fig2_encuentro.png"))
