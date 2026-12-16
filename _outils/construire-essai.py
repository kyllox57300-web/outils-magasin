#!/usr/bin/env python3
"""Construit la version d'essai CHIFFRÉE des outils : _essai/ (sources, non publiées) -> essai/ (publié, …/outils-magasin/essai/).

- Chaque page HTML est chiffrée (AES-256-GCM, clé tirée du code d'accès par PBKDF2-SHA256, 600 000 tours) :
  sans le code, la page publiée et le fichier sur GitHub ne contiennent qu'un bloc illisible.
- Le code n'est jamais écrit dans le dépôt : il est demandé au lancement du script (ou variable ESSAI_CODE).
- Une fois le code tapé, la clé est gardée sur l'appareil (localStorage « essai-cle ») ; le ruban « VERSION D'ESSAI · 🔒 »
  en bas à gauche reverrouille l'appareil.
- Le « sel » est gardé dans _outils/essai-sel.txt : le garder permet de reconstruire sans redemander le code aux appareils.
Usage : python3 _outils/construire-essai.py
"""
import base64, getpass, hashlib, os, re, shutil, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.normpath(os.path.join(ICI, ".."))
SRC, DST = os.path.join(RACINE, "_essai"), os.path.join(RACINE, "essai")
TOURS = 600000

RUBAN = """<meta name="robots" content="noindex,nofollow"><style>@media print{#essaiRuban{display:none!important}}</style><script>addEventListener("DOMContentLoaded",function(){var r=document.createElement("div");r.id="essaiRuban";r.title="Reverrouiller cet appareil";r.textContent="VERSION D'ESSAI · 🔒";
r.style.cssText="position:fixed;left:0;bottom:0;z-index:2147483646;background:#fab61f;color:#0a3a5c;font:800 12px system-ui,sans-serif;letter-spacing:.06em;padding:6px 12px;border-top-right-radius:8px;cursor:pointer";
r.onclick=function(){try{localStorage.removeItem("essai-cle")}catch(e){}location.reload()};document.body.appendChild(r)});</script>"""

PORTE = """<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>Outils du magasin · version d'essai</title>
<style>body{margin:0;min-height:100vh;background:#0078bf;color:#fff;font:17px system-ui,-apple-system,"Segoe UI",sans-serif;display:flex;align-items:center;justify-content:center}
form{display:none;flex-direction:column;align-items:center;gap:14px;padding:20px;text-align:center}
b{font-size:1.6rem}input,button{font:inherit;padding:12px 14px;border-radius:10px;border:0}input{font-size:1.15rem;text-align:center;width:min(340px,88vw)}
button{font-weight:700;background:#fab61f;color:#0a3a5c;cursor:pointer;padding:12px 28px}small{min-height:1.2em}</style></head>
<body><form id="f"><b>Outils du magasin · version d'essai</b><span>Tape le code d'accès de la version d'essai.</span>
<input id="c" autocomplete="off" autocapitalize="characters" spellcheck="false" aria-label="Code d'accès"><button>Entrer</button><small id="m"></small></form>
<script type="application/octet-stream" id="d">%(data)s</script>
<script>
(function(){
const SEL = "%(sel)s", IV = "%(iv)s", TOURS = %(tours)d, K = "essai-cle";
const b64 = s => Uint8Array.from(atob(s), c => c.charCodeAt(0)), hex = a => Array.from(a, b => b.toString(16).padStart(2, "0")).join("");
async function ouvre(brut){
  const cle = await crypto.subtle.importKey("raw", brut, "AES-GCM", false, ["decrypt"]);
  const page = await crypto.subtle.decrypt({name: "AES-GCM", iv: b64(IV)}, cle, b64(document.getElementById("d").textContent.trim()));
  const html = new TextDecoder().decode(page);
  // la page d'accueil chiffrée doit être entièrement lue avant d'être remplacée (sinon document.open est ignoré)
  if(document.readyState !== "complete") await new Promise(r => addEventListener("load", r, {once: true}));
  document.open(); document.write(html); document.close();
}
const f = document.getElementById("f"), c = document.getElementById("c"), m = document.getElementById("m");
const montre = () => { f.style.display = "flex"; c.focus(); };
let garde = null; try{ garde = localStorage.getItem(K); }catch(e){}
if(garde && /^[0-9a-f]{64}$/.test(garde)) ouvre(Uint8Array.from(garde.match(/../g), h => parseInt(h, 16))).catch(() => { try{ localStorage.removeItem(K); }catch(e){} montre(); });
else montre();
f.addEventListener("submit", async e => {
  e.preventDefault(); m.textContent = "Vérification…";
  try{
    const base = await crypto.subtle.importKey("raw", new TextEncoder().encode(c.value.trim().toUpperCase()), "PBKDF2", false, ["deriveBits"]);
    const brut = new Uint8Array(await crypto.subtle.deriveBits({name: "PBKDF2", hash: "SHA-256", salt: b64(SEL), iterations: TOURS}, base, 256));
    await ouvre(brut); try{ localStorage.setItem(K, hex(brut)); }catch(e){}
  }catch(err){ m.textContent = "Code incorrect."; c.select(); }
});
})();
</script></body></html>
"""

def main():
    code = (os.environ.get("ESSAI_CODE") or getpass.getpass("Code d'accès de la version d'essai : ")).strip().upper()
    if len(code) < 10: sys.exit("Code trop court (10 caractères au moins).")
    fsel = os.path.join(ICI, "essai-sel.txt")
    if not os.path.exists(fsel): open(fsel, "w").write(base64.b64encode(os.urandom(16)).decode())
    sel = base64.b64decode(open(fsel).read().strip())
    cle = hashlib.pbkdf2_hmac("sha256", code.encode(), sel, TOURS, 32)
    aes = AESGCM(cle)
    if os.path.isdir(DST): shutil.rmtree(DST)
    n = 0
    for racine, _, fichiers in os.walk(SRC):
        cible = os.path.join(DST, os.path.relpath(racine, SRC)); os.makedirs(cible, exist_ok=True)
        for nom in fichiers:
            a, b = os.path.join(racine, nom), os.path.join(cible, nom)
            if not nom.endswith(".html"): shutil.copy(a, b); continue
            s = open(a, encoding="utf-8").read()
            s = re.sub(r"(<head[^>]*>)", lambda m: m.group(1) + RUBAN, s, count=1, flags=re.I)
            iv = os.urandom(12)
            data = base64.b64encode(aes.encrypt(iv, s.encode("utf-8"), None)).decode()
            open(b, "w", encoding="utf-8").write(PORTE % {"data": data, "sel": base64.b64encode(sel).decode(), "iv": base64.b64encode(iv).decode(), "tours": TOURS})
            n += 1
    print(f"essai/ construit : {n} pages chiffrées.")

if __name__ == "__main__":
    main()
