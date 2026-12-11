// /api/image?u=https://assets-big.cdn-mousquetaires.com/…jpg  →  la photo, lisible par l'outil
// N'accepte que les photos du site de l'enseigne (pas un relais ouvert vers n'importe quel site).
import { CDN, ENTETES, CACHE_LONG, NAVIGATEUR } from "./commun.mjs";

export default async (req) => {
  let u;
  try{ u = new URL(new URL(req.url).searchParams.get("u") || ""); }catch(e){ return new Response("adresse incorrecte", { status: 400, headers: ENTETES }); }
  if(u.protocol !== "https:" || u.hostname !== CDN || !/\.(jpe?g|png|webp)$/i.test(u.pathname)) return new Response("photo refusée", { status: 400, headers: ENTETES });
  try{
    const r = await fetch(u, { headers: { "User-Agent": NAVIGATEUR }, signal: AbortSignal.timeout(8000) });
    const type = r.headers.get("content-type") || "";
    if(!r.ok || !type.startsWith("image/")) return new Response("photo introuvable", { status: 404, headers: ENTETES });
    const buf = await r.arrayBuffer();
    if(buf.byteLength > 5e6) return new Response("photo trop lourde", { status: 413, headers: ENTETES });
    return new Response(buf, { headers: { "Content-Type": type, ...ENTETES, ...CACHE_LONG } });
  }catch(e){
    return new Response("site injoignable", { status: 502, headers: ENTETES });
  }
};
