// /api/produit?ean=3501707702909&site=bricocash  →  { nom, nomCourt, image }
// Une seule requête vers le site par appel, et la réponse est gardée en cache (voir commun.mjs).
import { SITES, CDN, CACHE_LONG, CACHE_COURT, CACHE_ERREUR, NAVIGATEUR, json } from "./commun.mjs";
import { lireFiche } from "./nom.mjs";

export default async (req) => {
  const q = new URL(req.url).searchParams;
  const ean = (q.get("ean") || "").replace(/\D/g, ""), host = SITES[q.get("site") || "bricocash"];
  if(!host || ean.length < 8 || ean.length > 14) return json({ erreur: "code EAN ou site incorrect" }, CACHE_COURT);
  try{
    const r = await fetch(`https://${host}/p/produit/${ean}`, { headers: { "User-Agent": NAVIGATEUR, "Accept-Language": "fr-FR" }, redirect: "follow", signal: AbortSignal.timeout(8000) });
    // Produit absent du site (404) : gardé un jour ; autre refus du site : 5 minutes seulement
    if(!r.ok) return json({ ean, trouve: false, statut: r.status }, r.status === 404 ? CACHE_COURT : CACHE_ERREUR);
    const html = await r.text(), fiche = lireFiche(html, CDN);
    if(!fiche.nom && !fiche.image) return json({ ean, trouve: false, statut: r.status, taille: html.length, adresse: r.url }, CACHE_ERREUR);
    return json({ ean, trouve: true, ...fiche }, CACHE_LONG);
  }catch(e){
    return json({ ean, erreur: "site injoignable" }, { "Cache-Control": "no-store" });
  }
};
