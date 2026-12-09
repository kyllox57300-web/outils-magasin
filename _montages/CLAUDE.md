# Montages vidéo TikTok : Brico Cash Fameck

Dossier des pubs vidéo du magasin : rushs bruts → montage → vidéos finies prêtes à publier.
Il est rangé dans le dépôt du site d'outils ; le « _ » du nom de dossier le tient **hors du site publié** (GitHub Pages ignore les dossiers en « _ »).
**Tous les chemins ci-dessous partent de `_montages/`** ; lancer les commandes depuis ce dossier (`cd _montages`).
Interface, textes et explications **en français**, ton simple. Sur TikTok on tutoie (« Viens nous voir ! »).

## Le magasin
- **Brico Cash Fameck**, ZAC de la Feltière, avenue François-Mitterrand, 57290 Fameck.
- **Horaires** : du lundi au samedi, 7 h – 19 h (fermé le dimanche). Vérifier les jours fériés et horaires spéciaux avant chaque vidéo.
- **Slogan** : « + de stock, + de prix bas ». **Ton** : « on se parle cash », phrases courtes, une pointe d'humour.

## Dossiers
| Dossier | Contenu |
|---|---|
| `rushs/` | Photos et vidéos brutes, un sous-dossier par projet : `rushs/AAAA-MM-sujet/` (ex. `rushs/2026-11-black-friday/`). **Ne jamais modifier ni écraser un rush.** |
| `musiques/` | Sons **libres de droits pour un usage commercial** uniquement. Chaque fichier est listé dans `musiques/LISEZMOI.md` avec sa source et sa licence. |
| `logo/` | Logo du magasin (`brico-cash-fameck.jpg`, fond blanc). Ne jamais le modifier (couleurs, proportions, typo) : le poser sur une carte blanche ou un fond lisible. |
| `exports/` | Vidéos finies : `exports/AAAA-MM-sujet/BricoCash_Fameck_<Sujet>_<durée>s_<avec\|sans>_musique.mp4` |
| `polices/` | Polices de la charte : Bebas Neue (titres, substitut de Dreamwalker) et Barlow Condensed (textes, substitut de DIN Next). Licence OFL. |
| `voix/` | Voix off de synthèse : modèle de voix française (Piper SIWIS, CC BY 4.0), scripts calés sur les plans. Voir `voix/LISEZMOI.md`. |
| `outils/` | Moteur de montage « motion design » (textes animés, étiquettes prix, carton de fin) et générateur de musique maison. |
| `../.claude/skills/ffmpeg-skill/` | Skill de montage local (kajisho5/ffmpeg-skill 4.7.1, MIT, relu : aucun envoi réseau). Voir `PROVENANCE.txt`. |

## Dépôt par le téléphone : page « Dépôt vidéos TikTok »
- Page privée (artifact claude.ai) du dépôt d'origine : https://claude.ai/artifact/BgU9n7P8Mo8TvxZQc5VLrd
  **Dans une copie (fork) du dépôt**, la page est celle de la personne, notée dans `page-depot/ma-page.txt` : utiliser celle-là partout ci-dessous.
  Ceux qui envoient des vidéos doivent y avoir l'accès « peut modifier » (menu Partager de la page).
- Chaque envoi est une fiche de la collection `envois` de la page : `sujet`, `consignes`, `versions`, `fichiers` (`asset`, `nom`, `taille`, `type`), `date`, `statut` (`a_monter`, `en_cours`, `pret`).
  Les vidéos sont des fichiers de la page (32 Mo maximum chacun) ; les `.mov` d'iPhone y sont rangés comme `video/mp4`, ffmpeg les lit normalement.
- Quand on demande « monte l'envoi X de la page Dépôt vidéos » :
  1. Lire la fiche (`ArtifactData` `query` sur `envois`), la passer en `en_cours`.
  2. Télécharger chaque fichier : `Artifact` `read` avec `url` de la page et `path` = l'`asset`, `out_dir` = `rushs/AAAA-MM-sujet/` ; renommer avec le `nom` d'origine. Vérifier la définition (`ffprobe`) et signaler une vidéo trop petite.
  3. Monter en suivant toutes les règles ci-dessous ; les `consignes` de la fiche donnent l'offre et les prix (ne rien inventer).
  4. Livrer sur la page : envoyer les vidéos finies (`Artifact` `publish` avec `asset: true` et `file_paths` ; au-dessus de 32 Mo, réencoder en `-crf 21 -maxrate 9M -bufsize 18M`), ajouter une fiche par vidéo dans `videos` (`titre`, `detail`, `asset`, `fichier`, `sujet`, `date`), passer l'envoi en `pret`. Livrer aussi dans `exports/` et dans la conversation, comme d'habitude.
- Les rushs reçus par la page restent privés : **ne pas les pousser dans le dépôt public** (seulement les vidéos finies, qui partent de toute façon sur TikTok).

## Montage automatique
- Une tâche programmée « Montage auto des pubs TikTok » peut réveiller la session Claude « Montages TikTok automatiques » toutes les heures (8 h – 19 h, du lundi au samedi, heure de Paris).
  **En pause depuis le 9/12/2026** (demande de l'utilisateur, pour économiser l'abonnement) : ne pas la réactiver sans qu'il le demande. En attendant, on monte quand il le dit.
  Elle monte le plus ancien envoi `a_monter`, un seul à la fois, puis le passe en `pret` (champs `legendes` et `note`) ou en `bloque` (champ `note`).
- Le propriétaire de la page peut aussi appuyer sur « Lancer le montage maintenant » (rubrique « Envois »).
- **Dépôt par GitHub** : mettre les vidéos dans `_montages/rushs/AAAA-MM-sujet/` sur `main`, avec un fichier `consignes.txt` qui dit ce que la pub doit dire (offre, prix exacts, dates). La vérification suivante crée l'envoi sur la page (`source` = `github`, `dossier` = le chemin) et le monte.

## Créer sa propre page de dépôt (autre personne, dans sa copie du dépôt)
Quand quelqu'un dit « Crée ma page Dépôt vidéos TikTok et mon montage automatique » (Claude Code ouvert sur sa copie du dépôt) :
1. **Publier la page** : `Artifact` publish de `page-depot/depot.html` (icône `video`, nouveau fichier de travail, pas d'`url`) avec
   `capabilities` = `{"db":{},"assets":{},"user":{"scopes":["profile"]},"downloads":true,"mcp":{"servers":[{"server":"Claude Code Remote","tools":["fire_trigger"]}]}}`.
   Écrire l'URL obtenue dans `page-depot/ma-page.txt`, commit et push sur sa copie.
2. **Créer la session de montage** : `create_session` avec `source_url` = l'adresse GitHub de sa copie, titre « Montages TikTok automatiques »,
   prompt « Tu es la session de montage des pubs TikTok du magasin. Lis _montages/CLAUDE.md, puis réponds seulement « Prête ». » Attendre « Prête ».
   (Une tâche qui crée une session neuve à chaque fois n'a pas accès au dépôt : il faut cette session fixe.)
3. **Créer la tâche** : `create_trigger` avec `persistent_session_id` = cette session, nom « Montage auto des pubs TikTok »,
   `cron_expression` `CRON_TZ=Europe/Paris 7 8-19 * * 1-6`, et le prompt modèle ci-dessous (avec l'URL de sa page).
   Puis la mettre en pause (`update_trigger` `enabled: false`), sauf si la personne veut une vérification toutes les heures
   (ça consomme son abonnement même quand personne n'envoie rien). Le bouton de la page marche même tâche en pause.
4. **Relier le bouton** : `ArtifactData` `set` sur la page, collection `reglages`, document `montage`, `{"tache": "trig_…"}`.
   Le bouton « Lancer le montage maintenant » n'apparaît qu'au propriétaire de la page ; au premier appui, la page demande d'autoriser le connecteur Claude Code Remote.
5. **Donner la page** à la personne : l'ajouter à l'écran d'accueil du téléphone, la partager (« peut modifier », menu Partager) avec ceux qui filment.

Prompt modèle de la tâche (remplacer `URL_DE_LA_PAGE`) :
```
Vérification des envois (personne ne surveille : ne pose aucune question).
1. D'abord, et rien d'autre : avec ArtifactData, liste la collection `envois` de la page URL_DE_LA_PAGE. S'il n'y a aucun envoi au statut `a_monter`, réponds seulement « Rien à monter » et arrête-toi.
2. Sinon : `git pull` (règles à jour), relis `_montages/CLAUDE.md`, prends l'envoi `a_monter` le plus ancien (un seul à la fois), passe-le en `en_cours` et suis toute la marche de `_montages/CLAUDE.md` : récupérer les fichiers, choisir les plans, monter en prenant `_montages/outils/etiquettes_2026.py` comme modèle, musique maison, voix off si demandée, toutes les versions demandées, toutes les vérifications. N'invente aucun prix ni aucune offre : seulement ce qui est dans les consignes ou lisible sur les affiches filmées.
3. Livre sur la page : vidéos finies en fichiers de la page, une fiche par vidéo dans `videos`, et l'envoi passe en `pret` avec un champ `legendes` (liste de 3 légendes avec hashtags locaux, plus la mention CC BY de la voix si voix off) et un champ `note` (phrases écrites par toi, points à écouter ou vérifier, qualité des rushs).
4. Si quelque chose t'empêche de finir : passe l'envoi en `bloque` avec un champ `note` qui explique simplement le problème et ce qu'il faut faire.
5. Ne mets jamais dans le dépôt les rushs venus de la page (ils sont privés). Supprime les fichiers de travail du montage une fois livré. Termine par 3 lignes : sujet, vidéos livrées, points à vérifier.
```
- La page modèle `page-depot/depot.html` ne contient aucun identifiant : chaque page lit sa tâche dans `reglages/montage`.
  Après un changement de la page, recopier ici la nouvelle version (sans identifiant ni URL personnelle).

## Règles de montage (obligatoires)
1. **Format TikTok** : vertical 9:16, **1080 × 1920**, **MP4 H.264** (High, yuv420p, 30 images/s), son AAC 48 kHz.
   Toujours une version de **20 à 30 s** et, si demandé, une courte de **10 à 15 s**.
2. **Les 2 premières secondes accrochent** : le plus beau produit ou l'offre, texte choc (« −50 % », prix, question cash), petit zoom/flash.
3. **Plans courts et rythmés** : 0,5 à 2 s par plan, **coupes sur les temps de la musique** (120 BPM = une coupe toutes les 0,5 s ou 1 s).
   Couper les passages flous, mal cadrés, trop bougés ou inutiles ; ne jamais faire chevaucher un plan sur une coupe du rush (repérer les coupes avec `scenes.py` ou `select='gt(scene,0.12)'`). Zooms doux (1,0 → 1,1) sur les produits.
4. **Textes gros, lisibles et au centre** : contour noir épais ou fond plein (pastille), police Bebas Neue.
   **Zone sûre** : x entre 120 et 940 px, y entre 250 et 1450 px. **Jamais en bas (y > 1500) ni à droite (x > 940)** : les boutons et la légende TikTok les cachent.
   Orthographe française soignée : accents en capitales (É, À), espace insécable avant « ! » et « % », prix au format `11,45 €`.
5. **Toujours finir** (3 à 5 s) par : logo ou nom du magasin, **adresse**, **horaires** et un **appel à l'action** (« Viens nous voir ! »).
6. **Musique** : uniquement **libre de droits pour un usage commercial** (source et licence notées dans `musiques/LISEZMOI.md`), volume −14 LUFS.
   **Toujours livrer aussi une version sans musique** (l'équipe ajoute la musique dans TikTok, bibliothèque commerciale pour un compte pro).
7. **Améliorer l'image** : luminosité, contraste et saturation (`eq`), netteté (`unsharp`), sans exagérer ; plans de nuit sans écraser les noirs.

## Dépôt public : faire attention
Le dépôt est **public** (obligatoire pour le site gratuit) : tout le monde peut voir et télécharger ce qui y est mis, mais personne ne peut le modifier sans invitation.
- N'y mettre que ce qui pourrait passer sur TikTok : pas de documents internes, d'export Excel, de prix d'achat, de marges, de stock chiffré, de plannings, de visages de clients, de numéros de téléphone ou d'adresses e-mail.
- Couper ou flouter au montage tout ce qui est sensible dans un rush (écran de caisse, document sur un bureau, plaque d'immatriculation, client reconnaissable).
- Dans le doute, ne pas déposer et demander d'abord.

## Autres règles
- **Prix et promos** : recopier exactement ce qui est écrit sur les affiches/étiquettes filmées (prix, %, dates, « dans la limite des stocks »). N'inventer aucune offre, aucun chiffre.
- **Confidentialité** : jamais de prix d'achat, de marge ni de stock chiffré dans une vidéo.
- **Personnes** : pas de client reconnaissable sans son accord ; l'équipe seulement si elle est d'accord.
- **Charte** : jaune `#fab61f`, bleu `#0078bf`, noir, blanc, gris `#575656`. Black Friday = noir et jaune ; rouge `#e30513` réservé aux Arrivages.
- Rushs reçus en petite définition (envoi depuis la Photothèque iPhone) : le signaler et conseiller l'envoi depuis l'app **Fichiers**.
- S'il manque des images, dire exactement quoi filmer : plan, durée (5 à 8 s), angle, téléphone **vertical**, **1080p 30 i/s**.

## Voix off
- Personne de l'équipe ne parle : utiliser la **voix de synthèse** (`outils/voix_off.py`, voir `voix/LISEZMOI.md`).
- Phrases courtes, calées sur les plans (une phrase par plan produit, prix dits « onze quarante-cinq »), ton dynamique ; vérifier la prononciation (« Black Friday » s'écrit « Blak Fraille-dé »).
- Livrer alors 4 versions : sans musique, avec musique, voix sans musique, voix et musique.
- Toujours rappeler la **mention CC BY 4.0** à mettre dans la légende TikTok.

## Comment monter
- **Opérations simples** (couper, recadrer en 9:16, logo, titre, musique, volume, export, contrôle) : skill `ffmpeg-skill`
  (`python3 ../.claude/skills/ffmpeg-skill/scripts/<outil>.py …`, voir son `SKILL.md`).
- **Pub promo avec textes animés et étiquettes prix** : copier `outils/black_friday_2026.py` en `outils/<projet>.py`,
  changer les plans (`seg(fichier, début, durée, zoom…)`) et les textes, puis
  `python3 outils/<projet>.py longue exports/<projet>/longue.mp4` (moteur : `outils/montage.py`).
- **Musique maison libre de droits** (120 BPM) : `python3 outils/musique.py DUREE DEBUT_CARTON_FIN sortie.wav`.

## Vérifier la vidéo finale AVANT de la donner
1. `python3 ../.claude/skills/ffmpeg-skill/scripts/check.py FICHIER.mp4 --platform tiktok` : tout doit passer (1080 × 1920, H.264, 30 i/s).
2. `ffprobe` : durée dans la fourchette demandée ; décodage complet sans erreur (`ffmpeg -v error -i FICHIER.mp4 -f null -`).
3. **Regarder les images** : planche de 8 à 10 images clés (`look.py FICHIER.mp4 --tiles 3x3`, ou extraction aux moments où chaque texte est entier),
   avec la zone interdite dessinée : aucun texte coupé, caché ou hors zone sûre ; pas de plan flou ou d'une autre prise.
4. Relire chaque texte : orthographe, accents, prix identiques aux affiches.
5. Version avec musique : environ −14 LUFS (`ebur128`), pas de saturation.

## Livrer
- Mettre les vidéos dans `exports/AAAA-MM-sujet/`, faire un commit et pousser la branche de travail (jamais directement sur `main` sans accord : `main` publie le site) ; envoyer aussi les fichiers dans la conversation.
- **Facebook et Instagram** : les mêmes vidéos servent telles quelles en Reels (même format 9:16). Mention CC BY de la voix aussi dans le texte du post.
  Si un Claude publie lui-même (connecteur Facebook), **toujours montrer d'abord la vidéo et le texte à la personne et attendre son accord** : Claude n'entend pas le son et ne doit pas publier seul.
- Proposer 3 idées de légende avec hashtags locaux (#Fameck #Thionville #Moselle #Lorraine #ValDeFensch #Hayange #Florange #Uckange…).
- GitHub refuse les fichiers de plus de 100 Mo (25 Mo par l'envoi du navigateur) : découper ou réduire les rushs trop lourds.
