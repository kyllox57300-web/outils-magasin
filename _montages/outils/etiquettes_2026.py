# Pub « Nouveau : les étiquettes électroniques arrivent » (envoi « Changement » de la page Dépôt vidéos, décembre 2026)
# Rushs : rushs/2026-12-changement/ (1 vidéo d'allée 480 × 854, 2 photos de rayon 5712 × 4284)
#
# Usage (depuis _montages/) :
#   python3 outils/etiquettes_2026.py plaques                         (prépare les plans tirés des photos + la vidéo stabilisée)
#   python3 outils/etiquettes_2026.py longue exports/2026-12-etiquettes/longue.mp4
#   python3 outils/etiquettes_2026.py courte exports/2026-12-etiquettes/courte.mp4
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import montage
from montage import *
from PIL import Image

RUSH = ROOT + '/rushs/2026-12-changement/'
PL = ROOT + '/rushs/2026-12-changement/plans/'   # plans préparés (régénérables, pas des rushs)
PHOTO_A = RUSH + 'IMG_3359.jpeg'   # rayon mastics / colles, étiquettes en haut et au milieu
PHOTO_B = RUSH + 'IMG_3360.jpeg'   # rayon mastics, étiquette 11,90 €
VIDEO = RUSH + 'video-1FB52FD7.mov'
ALLEE = PL + 'allee_stab.mp4'
LBL990, PAN_A, PAN_B, COLLE, LBL1190 = (PL + n + '.mp4' for n in ('lbl990', 'pan_a', 'pan_b', 'colle', 'lbl1190'))

# ---------- plans tirés des photos ----------
def smooth(u): return u * u * (3 - 2 * u)

def plaque(photo, k0, k1, dur, out):
    """Mouvement de caméra dans une photo. k = (x, y, largeur, frac) : le point (x, y) de la photo
    est placé à la hauteur frac de l'image verticale, la largeur du cadrage est en pixels de la photo."""
    im = Image.open(photo).convert('RGB')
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
    trf = PL + 'allee.trf'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', VIDEO, '-vf', f'vidstabdetect=shakiness=8:accuracy=15:result={trf}', '-f', 'null', '-'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', VIDEO, '-vf', f'vidstabtransform=input={trf}:smoothing=20:zoom=6:optzoom=0,unsharp=5:5:0.6',
                    '-c:v', 'libx264', '-crf', '14', '-an', ALLEE], check=True)
    os.remove(trf)
    plaque(PHOTO_A, (2520, 875, 900, 0.55), (2520, 875, 680, 0.70), 3.0, LBL990)     # zoom sur l'étiquette 9,90 €
    plaque(PHOTO_A, (1300, 2142, 2400, 0.5), (4400, 2142, 2400, 0.5), 3.5, PAN_A)   # panoramique du rayon
    plaque(PHOTO_B, (4400, 2142, 2400, 0.5), (1300, 2142, 2400, 0.5), 5.5, PAN_B)   # panoramique, autre sens
    plaque(PHOTO_A, (2120, 2045, 820, 0.62), (2965, 2045, 820, 0.62), 3.0, COLLE)   # d'une étiquette à l'autre
    plaque(PHOTO_B, (1745, 2170, 1000, 0.60), (1745, 2170, 760, 0.66), 2.0, LBL1190) # zoom sur l'étiquette 11,90 €

def seg(src, ss, dur, z0=1.0, z1=1.04, fx=(0.5, 0.5), fy=(0.5, 0.5), dim=0, dimlow=0):
    return dict(src=src, ss=ss, dur=dur, z0=z0, z1=z1, fx=fx, fy=fy, dim=dim, dimlow=dimlow)

# ---------- briques communes ----------
def hook(E, FL, SH):
    plan = [seg(LBL990, 0.0, 2.5, dim=0.15)]
    E += [El(pill('NOUVEAU' + NB + '!', 150, BLACK, YEL), 0.0, 2.5, 540, 400, 'slam'),
          El(big('LES ÉTIQUETTES', 140, WHITE, 11), 0.3, 2.5, 540, 600, 'pop'),
          El(big('ÉLECTRONIQUES', 140, YEL, 11), 0.55, 2.5, 540, 750, 'pop')]
    FL.append(0.0); SH.append((0.0, 0.25))
    return plan

def arrivent(t, E, SH, dur):
    E += [El(big('ELLES ARRIVENT', 165, WHITE, 12), t, t + dur, 540, 800, 'left'),
          El(big('EN RAYON' + NB + '!', 190, YEL, 12), t + 0.4, t + dur, 540, 990, 'right')]
    SH.append((t + 0.4, 0.2))
    return [seg(ALLEE, 1.6, 1.0, 1.0, 1.08, dim=0.3), seg(ALLEE, 3.9, dur - 1.0, 1.0, 1.08, dim=0.3)]

def a_jour(t, E, dur):
    E += [El(pill('LE PRIX', 130, WHITE, BLUE), t, t + dur, 540, 720, 'pop'),
          El(big('TOUJOURS À JOUR', 160, YEL, 12), t + 0.35, t + dur, 540, 900, 'slam')]
    return [seg(PAN_A, 0.0, dur, dim=0.3)]

def fin(t, dur, E, FL):
    E += [El(logo_card(780), t, t + dur, 540, 575, 'pop'),
          El(pill('NOUVEAU' + NB + ': ÉTIQUETTES ÉLECTRONIQUES', 66, BLACK, YEL), t + 0.4, t + dur, 540, 905, 'up'),
          El(big('ZAC DE LA FELTIÈRE · FAMECK', 70, WHITE, 6, path=BARLOW), t + 0.75, t + dur, 540, 1025, 'up'),
          El(big('DU LUNDI AU SAMEDI · 7' + NB + 'H – 19' + NB + 'H', 70, YEL, 6, path=BARLOW), t + 1.0, t + dur, 540, 1110, 'up'),
          El(pill('VIENS NOUS VOIR' + NB + '!', 140, BLACK, YEL, padx=44, pady=24), t + 1.5, t + dur, 540, 1290, 'pulse')]
    FL.append(t)
    return seg('END', 0.0, dur)

# ---------- version longue (22,5 s) ----------
def longue():
    E, FL, SH = [], [], []
    plan = hook(E, FL, SH); t = 2.5
    plan += arrivent(t, E, SH, 2.0); t += 2.0
    plan += a_jour(t, E, 3.0); t += 3.0
    plan.append(seg(COLLE, 0.0, 2.5, dim=0.2))
    E += [El(big('LISIBLES', 190, WHITE, 12), t, t + 2.5, 540, 560, 'pop'),
          El(big('D’UN COUP D’ŒIL', 150, YEL, 12), t + 0.35, t + 2.5, 540, 740, 'up')]
    t += 2.5
    plan.append(seg(PAN_B, 0.0, 3.0, dim=0.3))
    E += [El(big('RAYON APRÈS RAYON,', 140, WHITE, 11), t, t + 3.0, 540, 780, 'left'),
          El(pill('LE MAGASIN CHANGE' + NB + '!', 120, BLACK, YEL), t + 0.5, t + 3.0, 540, 960, 'slam')]
    SH.append((t + 0.5, 0.2)); t += 3.0
    plan += [seg(ALLEE, 5.5, 1.5, 1.0, 1.08, dim=0.3), seg(ALLEE, 7.5, 1.5, 1.0, 1.08, dim=0.3)]
    E += [El(pill('+ DE STOCK', 170, WHITE, BLUE), t, t + 3.0, 540, 830, 'left'),
          El(pill('+ DE PRIX BAS', 170, BLACK, YEL), t + 0.5, t + 3.0, 540, 1040, 'right')]
    t += 3.0
    plan.append(seg(LBL1190, 0.0, 1.5, dim=0.3))
    E += [El(big('RENDEZ-VOUS CHEZ', 150, WHITE, 11), t, t + 1.5, 540, 600, 'pop'),
          El(pill('BRICO CASH FAMECK', 130, WHITE, BLUE), t + 0.4, t + 1.5, 540, 780, 'slam')]
    SH.append((t + 0.4, 0.2)); t += 1.5
    plan.append(fin(t, 5.0, E, FL)); t += 5.0
    return plan, E, FL, SH, t

# ---------- version courte (12 s) ----------
def courte():
    E, FL, SH = [], [], []
    plan = hook(E, FL, SH); t = 2.5
    plan += arrivent(t, E, SH, 2.0); t += 2.0
    plan += a_jour(t, E, 2.0); t += 2.0
    plan.append(seg(PAN_B, 1.0, 1.5, dim=0.3))
    E += [El(pill('LE MAGASIN CHANGE' + NB + '!', 120, BLACK, YEL), t, t + 1.5, 540, 880, 'slam')]
    SH.append((t, 0.2)); t += 1.5
    plan.append(fin(t, 4.0, E, FL)); t += 4.0
    return plan, E, FL, SH, t

if __name__ == '__main__':
    if sys.argv[1] == 'plaques':
        plaques(); sys.exit()
    which, out = sys.argv[1], sys.argv[2]
    montage.C = PAN_B   # fond flouté du carton de fin
    plan, E, FL, SH, total = {'longue': longue, 'courte': courte}[which]()
    json.dump({'total': total, 'end': total - plan[-1]['dur'], 'hits': FL[:-1],
               'cuts': [sum(p['dur'] for p in plan[:i]) for i in range(len(plan))]}, open(out + '.json', 'w'))
    render(plan, E, FL, SH, out, total)
