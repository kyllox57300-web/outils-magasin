# Serveur des photos (Netlify)

Petit serveur gratuit pour l'outil **Étiquettes de bacs** : avec le code EAN, il lit la fiche produit
de bricocash.fr (ou bricomarche.com) et renvoie la photo et un nom court. Une page web n'a pas le droit
de lire un autre site : c'est pour ça qu'il faut ce relais.

- `GET /api/produit?ean=…&site=bricocash|bricomarche` → `{ trouve, nom, nomCourt, image }`
- `GET /api/image?u=…` → la photo (seulement depuis `assets-big.cdn-mousquetaires.com`)
- En douceur pour le site : l'outil demande un produit à la fois avec une pause, et Netlify garde chaque réponse en cache (30 jours).
- Site Netlify : `outils-magasin-photos` → https://outils-magasin-photos.netlify.app (adresse écrite dans `SITE_API` des deux `etiquettes/index.html`).

Installer ou mettre à jour (depuis ce dossier, Netlify CLI connecté) :

    netlify deploy --prod --dir public --functions netlify/functions --site <id du site>

Première fois : `netlify sites:create --name outils-magasin-photos`, puis la commande ci-dessus.
