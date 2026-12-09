# Pub « L'hiver est là : n'oublie pas ton lave-glace » (envoi « Lave glace » de la page Dépôt vidéos, décembre 2026)
# Rushs : rushs/2026-12-lave-glace/ (2 photos de la palette, 5712 × 4284, à redresser : EXIF orientation 6)
# Prix lus sur les étiquettes : GO ON lave-glace hiver −10 °C 5 L = 7,90 € ; Total Wash lave-glace hiver 5 L = 10,20 € (−15 °C sur le bidon)
#
# Usage (depuis _montages/) :
#   python3 outils/lave_glace_2026.py plaques
#   python3 outils/lave_glace_2026.py courte exports/2026-12-lave-glace/courte.mp4
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import montage
from montage import *
from PIL import Image, ImageOps

RUSH = ROOT + '/rushs/2026-12-lave-glace/'
PL = RUSH + 'plans/'   # plans préparés (régénérables, pas des rushs)
PHOTO_A = RUSH + 'IMG_3183.jpeg'   # palette vue de loin, 2 étiquettes en bas
PHOTO_B = RUSH + 'IMG_3184.jpeg'   # palette de plus près
WIDE, GO_B, GO_L, WA_B, WA_L, FOND = (PL + n + '.mp4' for n in ('wide', 'go_bidons', 'go_prix', 'wash_bidons', 'wash_prix', 'fond'))

def smooth(u): return u * u * (3 - 2 * u)

def plaque(photo, k0, k1, dur, out):
    """Mouvement de caméra dans une photo. k = (x, y, largeur, frac) : le point (x, y) est placé
    à la hauteur frac de l'image verticale ; largeur du cadrage en pixels de la photo redressée."""
    im = ImageOps.exif_transpose(Image.open(photo)).convert('RGB')
    pw, ph = im.size
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    n = int(round(dur * FPS))
    for i in range(n):
        u = smooth(i / max(n - 1, 1))
        x, y, w, fr = (a + (b - a) * u for a, b in zip(k0, k1))
        h = w * H / W
        x0 = min(max(x - w / 2, 0), pw - w)
        y0 = min(max(y - fr * h, 0), ph - h)
        p.stdin.write(im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h)).tobytes())
    p.stdin.close(); p.wait()

def plaques():
    os.makedirs(PL, exist_ok=True)
    plaque(PHOTO_A, (2142, 3300, 3000, 0.5), (2142, 3300, 2500, 0.5), 2.5, WIDE)        # la palette, petit zoom
    plaque(PHOTO_B, (1150, 3300, 2100, 0.5), (1000, 3500, 1900, 0.5), 1.0, GO_B)        # bidons GO ON
    plaque(PHOTO_B, (800, 4780, 1700, 0.30), (800, 4780, 1450, 0.30), 1.5, GO_L)        # étiquette 7,90 €
    plaque(PHOTO_B, (3250, 3200, 2100, 0.5), (3350, 3400, 1900, 0.5), 1.0, WA_B)        # bidons Total Wash
    plaque(PHOTO_B, (2880, 4780, 1700, 0.30), (2880, 4780, 1450, 0.30), 1.5, WA_L)      # étiquette 10,20 €
    plaque(PHOTO_A, (2142, 2800, 3200, 0.5), (2142, 2800, 3000, 0.5), 4.5, FOND)        # fond flouté du carton de fin

def seg(src, ss, dur, z0=1.0, z1=1.03, fx=(0.5, 0.5), fy=(0.5, 0.5), dim=0, dimlow=0):
    return dict(src=src, ss=ss, dur=dur, z0=z0, z1=z1, fx=fx, fy=fy, dim=dim, dimlow=dimlow)

def prix(p):
    """Bloc prix de la charte : blanc sur bleu."""
    f = font(BEBAS, 230)
    b = f.getbbox(p)
    w, h = b[2] - b[0] + 100, b[3] - b[1] + 70
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 26, fill=BLUE, outline=WHITE, width=8)
    d.text((50 - b[0], 35 - b[1]), p, font=f, fill=WHITE)
    return shadowed(im, 12, 16, 160)

def produit(t, E, SH, bidons, label, nom, degre, p):
    E += [El(big(nom, 150, WHITE, 12), t, t + 2.5, 540, 430, 'left'),
          El(pill('LAVE-GLACE ' + degre + ' · 5' + NB + 'L', 84, BLACK, YEL), t + 0.25, t + 2.5, 540, 585, 'up'),
          El(prix(p), t + 1.0, t + 2.5, 540, 1150, 'tag')]
    SH.append((t + 1.0, 0.2))
    return [seg(bidons, 0.0, 1.0, dim=0.3), seg(label, 0.0, 1.5, dim=0.25, dimlow=0.3)]

def courte():
    E, FL, SH = [], [], []
    plan = [seg(WIDE, 0.0, 2.5, dim=0.2)]
    E += [El(pill('L’HIVER EST LÀ' + NB + '!', 150, WHITE, BLUE), 0.0, 2.5, 540, 520, 'slam'),
          El(big('N’OUBLIE PAS', 150, WHITE, 12), 0.35, 2.5, 540, 720, 'pop'),
          El(big('TON LAVE-GLACE' + NB + '!', 160, YEL, 12), 0.65, 2.5, 540, 880, 'pop')]
    FL.append(0.0); SH.append((0.0, 0.25))
    t = 2.5
    plan += produit(t, E, SH, GO_B, GO_L, 'GO ON' + NB + '!', 'HIVER −10' + NB + '°C', '7,90' + NB + '€'); t += 2.5
    plan += produit(t, E, SH, WA_B, WA_L, 'TOTAL WASH', 'HIVER', '10,20' + NB + '€'); t += 2.5
    dur = 4.5
    E += [El(logo_card(780), t, t + dur, 540, 575, 'pop'),
          El(pill('PENSE AU LAVE-GLACE' + NB + '!', 80, BLACK, YEL), t + 0.4, t + dur, 540, 905, 'up'),
          El(big('ZAC DE LA FELTIÈRE · FAMECK', 70, WHITE, 6, path=BARLOW), t + 0.75, t + dur, 540, 1025, 'up'),
          El(big('DU LUNDI AU SAMEDI · 7' + NB + 'H – 19' + NB + 'H', 70, YEL, 6, path=BARLOW), t + 1.0, t + dur, 540, 1110, 'up'),
          El(pill('VIENS NOUS VOIR' + NB + '!', 140, BLACK, YEL, padx=44, pady=24), t + 1.5, t + dur, 540, 1290, 'pulse')]
    FL.append(t)
    plan.append(seg('END', 0.0, dur)); t += dur
    return plan, E, FL, SH, t

if __name__ == '__main__':
    if sys.argv[1] == 'plaques':
        plaques(); sys.exit()
    which, out = sys.argv[1], sys.argv[2]
    montage.C = FOND
    plan, E, FL, SH, total = {'courte': courte}[which]()
    json.dump({'total': total, 'end': total - plan[-1]['dur'], 'hits': FL[:-1],
               'cuts': [sum(p['dur'] for p in plan[:i]) for i in range(len(plan))]}, open(out + '.json', 'w'))
    render(plan, E, FL, SH, out, total)
