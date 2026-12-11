// /api/produit?ean=3501707702909&site=bricocash  →  { nom, nomCourt, image }
// Une seule requête vers le site par appel, et la réponse est gardée en cache (voir commun.mjs).
import { SITES, CDN, CACHE_LONG, CACHE_COURT, NAVIGATEUR, json } from "./commun.mjs";
import { lireFiche } from "./nom.mjs";

export default async (req) => {
  const q = new URL(req.url).searchParams;
  const ean = (q.get("ean") || "").replace(/\D/g, ""), host = SITES[q.get("site") || "bricocash"];
  if(!host || ean.length < 8 || ean.length > 14) return json({ erreur: "code EAN ou site incorrect" }, CACHE_COURT);
  try{
    const r = await fetch(`https://${host}/p/produit/${ean}`, { headers: { "User-Agent": NAVIGATEUR, "Accept-Language": "fr-FR" }, redirect: "follow", signal: AbortSignal.timeout(8000) });
    if(!r.ok) return json({ ean, trouve: false }, CACHE_COURT);
    const fiche = lireFiche(await r.text(), CDN);
    if(!fiche.nom && !fiche.image) return json({ ean, trouve: false }, CACHE_COURT);
    return json({ ean, trouve: true, ...fiche }, CACHE_LONG);
  }catch(e){
    return json({ ean, erreur: "site injoignable" }, { "Cache-Control": "no-store" });
  }
};
