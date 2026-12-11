// Réglages communs aux deux fonctions
export const SITES = { bricocash: "www.bricocash.fr", bricomarche: "www.bricomarche.com" };
export const CDN = "assets-big.cdn-mousquetaires.com";
export const ENTETES = {
  "Access-Control-Allow-Origin": "*", // données publiques (fiches du site), rien de secret
  "Access-Control-Allow-Methods": "GET",
};
// Le réseau de Netlify garde la réponse : une même fiche n'est demandée au site
// qu'une fois par mois au plus, quel que soit le nombre d'étiquettes refaites.
export const CACHE_LONG = { "Cache-Control": "public, max-age=86400", "Netlify-CDN-Cache-Control": "public, durable, s-maxage=2592000" };
export const CACHE_COURT = { "Cache-Control": "public, max-age=3600", "Netlify-CDN-Cache-Control": "public, durable, s-maxage=86400" };
export const CACHE_ERREUR = { "Cache-Control": "no-store", "Netlify-CDN-Cache-Control": "public, s-maxage=300" };
export const NAVIGATEUR = "Mozilla/5.0 (outils magasin Brico Cash Fameck; etiquettes de bacs)";
export const json = (data, cache) => new Response(JSON.stringify(data), { headers: { "Content-Type": "application/json; charset=utf-8", ...ENTETES, ...cache } });
