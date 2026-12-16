#!/usr/bin/env python3
"""Panneau de contrôle des outils du magasin + compteur de visites.

1. Chiffre _outils/panneau-source.html -> controle/index.html (AES-256-GCM, clé = PBKDF2-SHA256 600 000 tours du code du panneau,
   sel dans _outils/panneau-sel.txt). Le code n'est jamais écrit dans le dépôt : variable PANNEAU_CODE ou demandé au lancement.
2. Met (ou remet à jour) le compteur de visites anonyme dans chaque outil, entre <!--compteur--> et <!--/compteur-->.
   Seulement des nombres par jour (Firestore stats/STAT-…/jours/AAAA-MM-JJ) : ni nom, ni IP, ni identifiant d'appareil.
   Pas dans suivi-location/ (cette page promet de ne rien envoyer).
Usage : python3 _outils/construire-panneau.py
"""
from datetime import datetime
from zoneinfo import ZoneInfo
import base64, getpass, hashlib, os, re, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.normpath(os.path.join(ICI, ".."))
TOURS = 600000
STAT = "STAT-1119F78BC8B5"   # clé du compteur (pas un secret : elle ne donne que des nombres)
PAGES = ["index.html", "affiches/index.html", "prix/index.html", "panneaux/index.html", "etiquettes/index.html", "photos/index.html",
         "qr/index.html", "calcul/index.html", "sav/index.html", "location/index.html", "t7200/index.html",
         "bricomarche/index.html", "bricomarche/affiches/index.html", "bricomarche/panneaux/index.html", "bricomarche/etiquettes/index.html",
         "bricomarche/qr/index.html", "bricomarche/calcul/index.html", "bricomarche/sav/index.html"]

COMPTEUR = """<!--compteur--><script>(function(){try{if(navigator.webdriver||location.protocol!=="https:")return;var P=location.pathname.split("/").filter(function(x){return x&&!/\\.html$/.test(x)});if(P[0]==="outils-magasin")P.shift();var pg=P[0]||"accueil";
var ok=["accueil","affiches","prix","panneaux","etiquettes","photos","qr","calcul","sav","location","t7200","controle","bricomarche"];if(ok.indexOf(pg)<0)return;
var d=new Date(),j=d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0");
var u="https://firestore.googleapis.com/v1/projects/depenses-noel/databases/(default)/documents:commit?key=AIzaSyDlwQCSjAe_80PiKyBWMhLu5eerQ2GX8-Y",doc="projects/depenses-noel/databases/(default)/documents/stats/%%STAT%%/jours/"+j;
var plus=function(f){return fetch(u,{method:"POST",keepalive:true,headers:{"Content-Type":"application/json"},body:JSON.stringify({writes:[{transform:{document:doc,fieldTransforms:[{fieldPath:f,increment:{integerValue:"1"}}]}}]})}).catch(function(){})};
var t=[pg];if(localStorage.getItem("visites-vu-jour")!==j){localStorage.setItem("visites-vu-jour",j);t.push("appareils")}if(!localStorage.getItem("visites-vu")){localStorage.setItem("visites-vu","1");t.push("nouveaux")}
t.reduce(function(p,f){return p.then(function(){return plus(f)})},Promise.resolve())}catch(e){}})();</script><!--/compteur-->""".replace("%%STAT%%", STAT)

PORTE = """<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>%(titre)s</title>
<style>body{margin:0;min-height:100vh;background:#0078bf;color:#fff;font:17px system-ui,-apple-system,"Segoe UI",sans-serif;display:flex;align-items:center;justify-content:center}
form{display:none;flex-direction:column;align-items:center;gap:14px;padding:20px;text-align:center}
b{font-size:1.6rem}input,button{font:inherit;padding:12px 14px;border-radius:10px;border:0}input{font-size:1.15rem;text-align:center;width:min(340px,88vw)}
button{font-weight:700;background:#fab61f;color:#0a3a5c;cursor:pointer;padding:12px 28px}small{min-height:1.2em}</style></head>
<body><form id="f"><b>%(titre)s</b><span>%(invite)s</span>
<input id="c" autocomplete="off" autocapitalize="characters" spellcheck="false" aria-label="Code d'accès"><button>Entrer</button><small id="m"></small></form>
<script type="application/octet-stream" id="d">%(data)s</script>
<script>
(function(){
const SEL = "%(sel)s", IV = "%(iv)s", TOURS = %(tours)d, K = "%(cle)s";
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

def compteurs():
    for rel in PAGES:
        p = os.path.join(RACINE, rel); s = open(p, encoding="utf-8").read()
        s = re.sub(r"<!--compteur-->.*?<!--/compteur-->", "", s, flags=re.S)
        s = re.sub(r"(<head[^>]*>)", lambda m: m.group(1) + COMPTEUR, s, count=1, flags=re.I)
        open(p, "w", encoding="utf-8").write(s)
    print(f"compteur mis dans {len(PAGES)} pages.")

def panneau():
    code = (os.environ.get("PANNEAU_CODE") or getpass.getpass("Code du panneau de contrôle : ")).strip().upper()
    if len(code) < 10: sys.exit("Code trop court (10 caractères au moins).")
    fsel = os.path.join(ICI, "panneau-sel.txt")
    if not os.path.exists(fsel): open(fsel, "w").write(base64.b64encode(os.urandom(16)).decode())
    sel = base64.b64decode(open(fsel).read().strip())
    aes = AESGCM(hashlib.pbkdf2_hmac("sha256", code.encode(), sel, TOURS, 32))
    s = open(os.path.join(ICI, "panneau-source.html"), encoding="utf-8").read()
    s = s.replace("%%STAT%%", STAT).replace("%%BUILD%%", datetime.now(ZoneInfo("Europe/Paris")).strftime("%d/%m/%Y à %H h %M"))
    s = re.sub(r"(<head[^>]*>)", lambda m: m.group(1) + COMPTEUR + '<meta name="robots" content="noindex,nofollow">', s, count=1, flags=re.I)
    iv = os.urandom(12)
    data = base64.b64encode(aes.encrypt(iv, s.encode("utf-8"), None)).decode()
    os.makedirs(os.path.join(RACINE, "controle"), exist_ok=True)
    open(os.path.join(RACINE, "controle", "index.html"), "w", encoding="utf-8").write(PORTE % {"data": data, "sel": base64.b64encode(sel).decode(),
        "iv": base64.b64encode(iv).decode(), "tours": TOURS, "titre": "Panneau de contrôle · Outils du magasin",
        "invite": "Tape le code du panneau de contrôle.", "cle": "panneau-cle"})
    print("controle/index.html chiffré.")

if __name__ == "__main__":
    compteurs(); panneau()
