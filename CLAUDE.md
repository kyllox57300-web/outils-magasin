# Outils du magasin Brico Cash Fameck

Site statique publié par GitHub Pages : https://kyllox57300-web.github.io/outils-magasin/ (ancien lien : …/reglages-t7200/, dépôt renommé en déc. 2026 ; les feuilles QR et la feuille SAV imprimées avec l’ancien lien sont à réimprimer)
Chaque outil est **un seul fichier `index.html` autonome** (logo, polices de secours et bibliothèques intégrés),
pour pouvoir aussi être copié sur le serveur du magasin et marcher sans Internet.

| Dossier | Outil |
|---|---|
| `/` | Page d'accueil, outils rangés par usage |
| `affiches/` | Affiches grand format (export Excel ou à la main ; **fichier d'opération** de la centrale (ex. soldes : EAN, Libellé, Prix point de vente, % de remise, Prix remisé ; P A et STOCK jamais lus) → toutes les affiches créées d'un coup, chaque produit garde sa remise, opération et dates reprises de la feuille OPERATION, arrondi « au centime » imposé ; référence ITM et éco-part retrouvées par l'EAN dans l'export des prix, remise %, tête de gondole, PDF A4 → A0 ; **bandeaux** tout en largeur : rack 280 × 100 ou 220 × 100 cm pour la T7200, et 297 × 105 mm imprimés 2 par feuille A4 paysage avec pointillés de découpe) |
| `prix/` | **1er prix / Prix baissé** : visuels fournis par la centrale (PDF Illustrator convertis en SVG, jamais modifiés) ; l'outil ajoute seulement produit et prix dans les zones vides (affiches A4, A5 = 2 par A4, A6 = 4 par A4 ; « Prix avant » barré + mention légale 30 jours sur Prix baissé), bandes 21 × 10 et 15 × 7,5 sous l'affiche, planches d'étiquettes 7 × 3, affiche SAS A3 et 80 × 120 avec le nombre de produits. Impression navigateur (PDF vectoriel). Pas de version Bricomarché |
| `panneaux/` | Panneaux magasin (modèles + « Mes modèles » mémorisés sur le PC ; A4, A3, A0, bandeau de rack 280 × 100 ou 220 × 100 ; jusqu'à 3 photos produit en cartes blanches avec légende jaune, marges vides coupées ; modèle « Bandeau produit ») |
| `etiquettes/` | Étiquettes de bacs au bleu de la charte #0078bf (pictogramme Lucide ou photo, logo en haut à droite ou au milieu, taille d'écriture au choix, bouton Dupliquer, flèche ⬆ ⬇ facultative par étiquette (bande jaune à gauche, flèche bleue), planches A4 ; bandeau 287 × 60 mm en A4 paysage ; deux cadres : **base du magasin** (export « édition 13 », gardée sur le PC en IndexedDB) et **liste à mettre en étiquettes** (codes ITM 8 / EAN ou liste avec LIBELLE, fichier ou codes collés) → toutes les étiquettes créées d'un coup ; code EAN gardé sur chaque ligne (clic = copié), 🔍 ouvre la fiche produit bricocash.fr/p/produit/EAN (sinon Google) ; bouton « Enregistrer en PDF » = vrai fichier PDF (html2canvas 200 dpi + jsPDF, une page par planche, fenêtre « Enregistrer sous » ou Téléchargements ; « display:contents » du logo en haut défait dans la copie), recherche par nom ou EAN) |
| `photos/` | Photos Facebook (habillage d'une photo de rayon, partage téléphone / enregistrement PC) |
| `qr/` | Feuilles QR à poser en rayon (mémorisées avec leur date d'impression dans la liste, pas sur la feuille ; réimpression ; toujours imprimées sur A4 : A5 = 2 par feuille, A6 = 4) |
| `calcul/` | Calculateurs clients (calcul simple au m², lino — rouleaux de 1 à 4 m, choisis par le client ou conseillés, un seul QR —, peinture, BA13, béton…) |
| `sav/` | Photos SAV + **bon de reprise marchandise** : le téléphone envoie le bon et les photos d'un n° de dossier, le PC les reçoit, les enregistre puis les supprime (Firebase du propriétaire, projet `depenses-noel` partagé avec l'appli « dépenses de Noël » : Firestore + code secret du magasin) |
| `location/` | **Location camions** (tablette réservée aux vendeurs, appli plein écran installable : `manifest.webmanifest`, `sw.js`, icônes à côté de `index.html`) : départ en **deux temps** : la **caisse** (client, permis, véhicule, formule, vérifications, caution, forfait, photos des papiers) → « appelle le vendeur » (liste « En attente du vendeur ») → le **vendeur** (état : km, carburant, propreté, équipements, véhicule vide ; photos guidées par case, **caméra dans la page** (getUserMedia, enchaîne les cases ; l'appareil photo d'Android rechargeait la page) ; page rechargée en pleine saisie depuis < 10 min hors signature = reprise à la même étape sans code), puis le client lit la décharge + CGV + mention données personnelles et signe au doigt (heure de signature dans le PDF). Copies des papiers avec filigrane « COPIE - LOCATION n° … ». **Code vendeur** à 4 chiffres (choisi sur la tablette, haché avec le code `LOC-…`) : demandé à l'ouverture, après 10 min sans toucher, pour les réglages, et pour revenir en arrière ou quitter l'écran quand le client a la tablette (signature) ; « code oublié » = taper le code `LOC-…` du script. Contrats gardés 1 an après le retour (dit sur le contrat), rangés par le magasin dans un dossier « location ». Retour : état, photos, prix calculé (forfait 20/45 €, 0,50 €/km carburant compris, après 19 h = ½ journée, gilet 10, triangle 10, cric 150, sangle 40), signature du client, puis code vendeur et étape **Paiement en caisse** : photo obligatoire du ticket de caisse (sauf rien à payer), mise dans le PDF de retour (client + magasin). Pas de ticket au départ (choix du 12/12). PDF jsPDF envoyé par un **script Google Apps** du compte bricocashfameck57@gmail.com au client et à pdv07479@mousquetaires.com (papiers d'identité : seulement au magasin). File d'attente si pas d'Internet. Sur la tablette : seulement les camions sortis (effacés au retour) et les e-mails pas encore partis. URL du script + code `LOC-…` mémorisés sur l'appareil, jamais dans le dépôt. Pas de version Bricomarché (loueur SAS TRIMY, Fameck) |
| `suivi-location/` | **Suivi location** (sur l'ordi du magasin, Chrome/Edge) : dossier des PDF reçus par e-mail choisi une fois (File System Access, poignée gardée en IndexedDB, autorisation lecture + modification) ; à chaque ouverture lit les nouveaux PDF (propriété Keywords « BRICOLOC1 » + JSON en base64 écrite par `location/` : id, camion, formule, dates, km, total, lignes ; **jamais de nom**) ; **efface tout seul** les PDF de la tablette (`location-depart|retour-…`, `papiers-…` avec l'id `L…`) 1 an après le retour (sinon le départ) ; les autres PDF ne sont jamais touchés. Dépenses saisies à la main (essence, entretien, autre). **Ventes de caisse** : import de l'Excel Mercalys « Entrées / Sorties » par article et par mois (codes 901 heure, 902 km, 903 ½ journée ; SheetJS intégré) : seulement Libellé, Année/Mois, Quantité, Valeur prix vente (jamais PA ni marge) ; pour les mois importés, ces ventes remplacent les contrats comme recettes (store `caisse`, base IndexedDB v2) ; plusieurs fichiers d'un coup ; cadre **Comparer les années** (tableau par année avec évolution, et recettes mois par mois par année). Totaux par an, mois, camion ; export CSV ; sauvegarde JSON. Effacer : ✕ sur une location ou une dépense, ou « Tout effacer » ; les locations effacées sont notées (kv `ignore`) pour ne pas revenir à la relecture des PDF. CSP `connect-src 'none'` : la page ne peut rien envoyer |
| `t7200/` | Réglages Epson SureColor T7200 (`bache.ssf`, `adhesif.ssf`) |
| `_montages/` | **Pas un outil du site** : montages vidéo TikTok (rushs, musiques, logo, exports). Hors du site publié grâce au « _ ». **Règles de montage : `_montages/CLAUDE.md`** (à lire avant tout montage). Skill de montage local : `.claude/skills/ffmpeg-skill/`. |

| `bricomarche/` | **Version Bricomarché Hayange** (demande du patron) : page d'accueil, `affiches/` (affiches prix NOE), et `panneaux/`, `etiquettes/`, `qr/`, `calcul/`, `sav/` aux couleurs Bricomarché |

L'outil **Affiches prix cuisine** n'est **pas** ici : il reste sur le serveur du magasin, que l'équipe met à jour.

## Version d'essai (`essai/`, depuis le 16/12/2026)
- **Les outils en ligne (dossiers à la racine) ne changent plus sans l'accord de Jérémie.** Toutes les améliorations se font dans `_essai/`
  (sources en clair, pas publiées grâce au « _ ») puis `python3 _outils/construire-essai.py` construit `essai/` (publié : …/outils-magasin/essai/).
- Chaque page de `essai/` est **chiffrée** (AES-256-GCM, clé = PBKDF2-SHA256 600 000 tours du code d'accès, sel dans `_outils/essai-sel.txt`) :
  sans le code, la page et le fichier sur GitHub sont illisibles. Le code **n'est jamais dans le dépôt** (variable `ESSAI_CODE` ou demandé au lancement).
  Clé gardée sur l'appareil après le premier code (`essai-cle`), ruban « VERSION D'ESSAI · 🔒 » en bas à gauche = reverrouiller. Pages en `noindex`.
- Même origine que le site en ligne : les mémoires (listes, code SAV, réglages location) sont partagées ; la location d'essai envoie de vrais e-mails.
- Toujours reconstruire `essai/` après un changement dans `_essai/`, et vérifier les pages déchiffrées (Playwright : code, puis chaque outil).
- Améliorations faites dans l'essai (16/12) : Photos Facebook au gabarit de la charte ; export Excel partagé (accueil + affiches, prix, étiquettes, Bricomarché aussi ;
  IndexedDB `outils-export-magasin` / `bm-outils-export-magasin`, clé `…-export-vu`, un fichier d'opération n'est jamais partagé) ; recherche d'outil sur l'accueil ;
  accueil sans glissement de côté sur téléphone.

## Règles à respecter
- **Confidentialité** : ne jamais lire ni afficher le **prix d'achat (PA)**, les **marges** ni le **stock**.
  Les outils lisent l'export Excel **dans le navigateur** (colonnes LIBELLE, P VENTE, ITM 8, EAN, ECO-PART, ACTIF) ; rien n'est envoyé.
- Interface et textes **en français**, ton simple ; tutoiement pour l'équipe, vouvoiement pour les clients (calculateurs).
- Vérifier chaque changement : rendu à l'écran **et** PDF (la capture html2canvas ne dessine pas les dégradés répétés : utiliser une image SVG).
- Tester aussi les **cas extrêmes**, pas seulement le modèle par défaut : photos (1 à 3, carrées / larges / hautes), titre sur deux lignes,
  textes au maximum de leur longueur, mot très long sans espace, chaque format, économie d'encre. Contrôler que rien ne sort du cadre,
  n'est coupé, ne se chevauche, n'est caché sous un bandeau ni illisible (même couleur que le fond). Les mesures de réduction
  (`shrink`) se font contenu calé en haut : un débordement centré n'est pas compté par `scrollHeight`.

## Charte graphique Brico Cash (communication externe, version du 23/01/24)
- **Couleurs** : jaune `#fab61f` (RVB 250-183-33), bleu RVB 0-120-191 (`#0078bf`), blanc, noir pour les textes,
  gris `#575656` (bas de page, bandeaux stockage), **rouge Arrivages `#e30513`** (prix blanc sur rouge).
  Fond OSB possible, toujours avec les couleurs principales.
- **Logo** : fichier fourni, jamais modifié (couleurs, proportions, typo). Sur fond bleu, blanc ou photo lisible.
- **Typographies** : Dreamwalker / Regular pour les accroches (opérations commerciales : Regular tout en capitales),
  DIN Next LT Pro pour les textes. Polices payantes : substitut en ligne **Bebas Neue** (titres).
- **Ton** : « on se parle cash » — phrases courtes, directes, une pointe d'humour.
- **Bloc prix** : courant = blanc sur bleu ; Arrivages = blanc sur rouge, « STOCK LIMITÉ ! » sur gris, garanties en noir sur orange.
- **Facebook (gabarit obligatoire)** : 3 bandes jaunes en haut à gauche sur fond blanc, **logo en bas et centré**.
  → L'outil `photos/` ne suit pas encore ce gabarit (logo en haut à gauche) : à adapter quand demandé.

## Affiches grand format (outil `affiches/`) : 4 modèles validés par le patron
4 opérations, **la couleur est imposée par l'opération** :
- **Black Friday** : noir et jaune ;
- **Soldes** : bleu et jaune ;
- **Promo** : orange ;
- **Déstockage** : bleu et jaune.
- **Prix rayon** (affiche de prix normal en rayon) : bleu et jaune, pas de bandeau (simple trait jaune sous le logo), toujours sans remise.
Plus un modèle libre **« Autre texte »** : le seul où l'équipe choisit le texte du bandeau (vide = sans bandeau)
et les couleurs (bleu et jaune, noir et jaune, orange). À garder.
Les autres bandeaux (Arrivage, Prix choc…) et le modèle « Arrivages de la charte » ont été retirés : ne pas les remettre sans demande.

## Photos SAV (`sav/`)
- Photos (produit, ticket de caisse), n° de dossier et **bon de reprise** (choix de Jérémie le 15/12 : le vendeur remplit tout le bon sur le téléphone, client compris).
  Le bon (champ `bon` du dossier : date, vendeur, article, ean, defaut, client, adresse, tel, mail, fournisseur, avoir, avoirMontant, sav, echange, accord)
  est **effacé de Firebase dès que le PC a enregistré le dossier** (`SAV-n°_bon-de-reprise.pdf`, jsPDF vectoriel, rangé avec les photos).
  Onglet « 📝 Bon de reprise » (PC) : bon A4 à imprimer vide, ou celui reçu (bouton du dossier) pour la signature au retour ; rien n'y est envoyé.
  Reste interdit : nom ou téléphone dans le n° de dossier ou le nom d'un scan.
- Pas de compte : un **code secret du magasin** `SAV-` + 12 caractères, créé sur le PC du SAV et mémorisé sur chaque appareil
  (les téléphones le reçoivent en scannant le QR « Relier un téléphone » ou la feuille A4 « Imprimer la feuille pour les vendeurs », via `#c=` dans l'adresse). Le code n'est jamais dans le dépôt.
- Données : `sav/{code}/dossiers/{id}` (`dossier`, `count`, `ready`, `saved`, `created`, `bon` facultatif) et `…/photos/{n}` (`n`, `data` en base64, < 1 Mo).
  Règles à publier dans la console : `sav/firestore.rules` (garde aussi les règles de l'appli Noël, même projet).
- **Caméra dans la page** (getUserMedia, ImageCapture si dispo) : Chrome sur Android ferme parfois la page quand l'appareil photo
  du téléphone s'ouvre (photo perdue au retour). Repli sur l'appareil photo du téléphone si la caméra est refusée.
- Photos réduites (≈ 1600 px, < 900 Ko) : pas de Cloud Storage (payant). Le `firebaseConfig` (non secret) est intégré au build.
- **Scanner** (onglet « 📄 Scanner ») : bords de la feuille trouvés tout seuls (plusieurs zones candidates : claire / depuis le centre jusqu'aux contours /
  couleur proche de la feuille ; enveloppe convexe réduite à 4 coins ; la plus plausible gagne),
  coins déplaçables au doigt, redressement (homographie), nettoyage du fond (noir et blanc par défaut). Les pages partent
  comme des photos avec `dossier` = « DOC:nom » (mêmes règles Firestore) ; le PC en fait un **PDF A4** (jsPDF).

## T7200
Réglages validés : bâche intissée 1000 mm = Enhanced Matte Paper ; adhésif Folex SIVC 914 mm = Premium Glossy Photo Paper ;
taille A0, « Ajuster à la largeur » décoché, impression des PDF en « Taille réelle » depuis Acrobat.
Bandeau de rack 280 × 100 ou 220 × 100 (économie d'encre cochée d'office : fond blanc) : bâche 1000 mm, taille définie par l'utilisateur 1000 × 2800 mm (ou 1000 × 2200), « Taille réelle ».
Affiche SAS 80 × 120 (outil `prix/`) : PDF enregistré depuis le navigateur, bâche, taille définie par l'utilisateur 800 × 1200 mm, « Taille réelle ».
Tout cela est expliqué à l'équipe sur la page `t7200/` (sections bandeau de rack, affiche SAS, tableau « Quel format, sur quelle imprimante »).

## Bricomarché (`bricomarche/`)
- Couleurs : rouge `#e30613`, brun foncé `#231a1b`, kraft `#c9a47a` / `#e8d6bf`, jaune `#f4e21b`. Typo : Oswald (libellés), Archivo Black (prix, accroches).
  Pas de logo sur les affiches NOE (le guide n'en met pas). **Logo officiel** : extrait tel quel du guide image prix (images détourées),
  rangé dans `bricomarche/logos/` (`logo-clair.png` pour fond foncé : BRICO blanc + MARCHÉ rouge ; `logo-fonce.png` pour fond clair).
  Ne jamais le redessiner ni le recomposer en texte. Étiquettes de bacs : version claire sur le fond brun, en haut à droite sur sa propre ligne.
  Panneaux, feuilles QR, feuille SAV : version foncée + « HAYANGE » dessous, dans un cartouche blanc sur bande kraft. « HAYANGE » est fait comme « FAMECK » sous le logo Brico Cash :
  Montserrat Extra-Bold, brun du logo `#361f21` (blanc sur les étiquettes), centré, collé sous le logo, lettres peu espacées.
  Étiquettes : « HAYANGE » en blanc sous le logo. Calculateurs et accueil : version claire + « Hayange ».
- `affiches/` : les 8 affiches **NOE** — fond de rayon : Générique, 1ers prix, Prix bas, Exclu, À saisir ; opérations : Promo, Soldes, Déstockage
  (prix barré, remise %, dates ; « - XX % » seulement sur Soldes ; Déstockage = « jusqu'à épuisement des stocks »).
  Code-barres **EAN-13** dessiné en SVG (vérifié au lecteur). Formats A6, A5, A4, A3, 60 × 80, 80 × 120. Même export Excel que Brico Cash.
- `panneaux/`, `etiquettes/`, `qr/`, `calcul/`, `sav/` de Bricomarché sont **dérivés des outils Brico Cash** (fichiers construits) :
  bleu → brun `#2b1b1c`, jaune → rouge `#e30613`, logo Brico Cash remplacé par le logo Bricomarché, textes « Brico Cash » remplacés, clés de mémoire préfixées `bm-`
  (le site est une seule origine : sans préfixe, les deux enseignes partageraient leurs listes et le code SAV). **Après chaque changement
  d'un outil Brico Cash, reconstruire la version Bricomarché** (même transformation). Photos SAV Bricomarché : même Firebase et mêmes règles,
  mais son propre code `SAV-…` (créé sur le PC du SAV Bricomarché).
- Les étiquettes Mercalys (Le bon choix, Pensez-y, Petits prix, Maintenant !, Promo !) ne sont **pas** faites. Le patron dira ce qui est inutile.

