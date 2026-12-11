// Lecture de la fiche produit : nom et photo (séparé pour pouvoir le tester)
const DECODE = { amp: "&", quot: '"', apos: "'", lt: "<", gt: ">", nbsp: " ", rsquo: "’", lsquo: "‘", laquo: "«", raquo: "»", deg: "°", oelig: "œ", OElig: "Œ", times: "×" };
// Lettres accentuées : &eacute; → é, &Agrave; → À…
const ACC = { acute: "\u0301", grave: "\u0300", circ: "\u0302", uml: "\u0308", cedil: "\u0327" };
const decode = s => s.replace(/&(#x?[0-9a-f]+|\w+);/gi, (m, e) => e[0] === "#" ? String.fromCodePoint(e[1].toLowerCase() === "x" ? parseInt(e.slice(2), 16) : +e.slice(1)) : (DECODE[e] ?? DECODE[e.toLowerCase()] ?? accent(e) ?? m));
function accent(e){ const m = e.match(/^([a-zA-Z])(acute|grave|circ|uml|cedil)$/); return m ? (m[1] + ACC[m[2]]).normalize("NFC") : undefined; }
const meta = (html, prop) => {
  const re = new RegExp(`<meta[^>]+(?:property|name)=["']${prop}["'][^>]*>`, "i"), tag = html.match(re)?.[0];
  return tag ? decode(tag.match(/content=["']([^"']*)["']/i)?.[1] ?? "").trim() : "";
};
export function lireFiche(html, cdn){
  let image = meta(html, "og:image");
  try{ if(new URL(image).hostname !== cdn) image = ""; }catch(e){ image = ""; }
  let nom = meta(html, "og:title").replace(/^\[|\]$/g, "").trim();
  if(!nom){ nom = decode(html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/i)?.[1]?.replace(/<[^>]+>/g, " ") ?? "").replace(/\s+/g, " ").trim(); }
  if(!nom){ nom = decode(html.match(/<title>([^<]*)<\/title>/i)?.[1] ?? "").replace(/\s*\|.*$/, "").trim(); }
  return { nom, nomCourt: nomCourt(nom), image };
}
// Nom court et lisible pour l'étiquette : sans tiret, nombres à la française, 45 caractères au plus
export function nomCourt(nom){
  let s = String(nom || "").replace(/\s+[-–—]\s+/g, " ").replace(/(\d)\.(\d)/g, "$1,$2")
    .replace(/(\d)(mm|cm|m|kg|g|l|ml|w|v|mah)\b/gi, "$1 $2").replace(/\s+/g, " ").trim();
  if(s.length > 45){ s = s.slice(0, 46).replace(/\s+\S*$/, "").replace(/[\s,;:(-]+$/, ""); }
  return s;
}
