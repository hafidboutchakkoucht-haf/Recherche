# Journal des décisions

Entrées les plus récentes en haut. Chaque conversation ajoute une entrée à la fin de son travail.

## 2026-12-10 (nuit) — Rubrique « Clés de lecture »
- L’entrée de menu « Fiches » devient « Clés de lecture » (EN Key readings, ES Claves de lectura, AR مفاتيح الفهم), nom choisi pour valoriser le travail du chercheur.
- La page `fiches/` devient la porte d’entrée de toutes les fiches de synthèse : Géopolitique (50), Droit pénal Maroc–France (section `#droit`, inchangée), Science politique et Économie politique « à paraître ».
- Textes dans `CLES` (`build.py`) ; libellé du menu dans `sections.py`. Fil d’Ariane « Clés de lecture » ajouté aux pages de géopolitique.
- Pour une nouvelle collection : ajouter une ligne dans `CLES` et dans la liste `colls` de `fiches_page`, puis retirer la mention « à paraître ».

## 2026-12-10 (soir) — Accès aux fiches de géopolitique
- L’auteur ne trouvait pas les fiches : le seul lien était dans « Ressources » en bas de l’accueil.
- Ajout d’un encart « Nouveau · La géopolitique en 50 fiches » en haut de la page Fiches, dans les quatre langues (`GEO_LINK` dans `build.py`).

## 2026-12-10 — Nouvelle ressource : « La géopolitique en 50 fiches »
- Page `geopolitique/` (sommaire, plan en 9 thèmes, recherche et filtres) et 50 pages de fiches : l’essentiel, repères datés, analyse, lecture critique, notions clés, sources numérotées, citation, fiche précédente et suivante.
- Données dans `geopolitique.json`, libellés dans `geopolitique.py`, génération dans `build.py` ; actualité arrêtée au 9 décembre 2026.
- Page en français seulement : lien ajouté dans les Ressources de l’accueil des quatre langues, avec la mention « en français ». Compteurs de l’accueil inchangés.
- À faire si l’auteur le souhaite : traductions anglaise, espagnole et arabe des 50 fiches ; version PDF imprimable.

## 2026-12-01 — Nouvelle étude : « Juger la génération Z »
- Ajout de l'étude de droit pénal comparé (Maroc, Kenya, Népal, Madagascar ; contrôles : Philippines, Pérou), 25 pages, dans les quatre langues (présentation, chiffres, plan, mots-clés, citation, BibTeX/RIS).
- PDF déposé dans `telechargements/` avec les métadonnées au nom de l'auteur ; recueil régénéré (140 pages).
- Chiffres de la page sans espace ni mot (« 2480 », « 8 », « 6 ») pour un affichage correct en arabe.
- Métadonnées du PDF « De l'ingénierie des promesses » mises au nom de l'auteur (contenu inchangé).
- Proposition en attente : reprise complète de l'étude de droit pénal comparé (2025) ; les trois autres études sont jugées conformes.

## 2026-11-25 — CNFPT nommé à la demande de l'auteur
- « Formation continue » : gestion de projet (CNFPT, Toulouse), dans les quatre langues. L'auteur a demandé de préciser l'organisme ; règle de CLAUDE.md mise à jour.

## 2026-11-25 — Formation en gestion de projet
- Ajout dans « Formation continue » : gestion de projet (Toulouse), sans nommer l'organisme national (règle de CLAUDE.md).

## 2026-11-25 — Fichier de consignes et journal
- Création de `CLAUDE.md` (règles permanentes) et de ce journal, pour que chaque nouvelle conversation reprenne le travail sans perte.

## 2026-11-25 — Parcours : formation continue et service public
- Ajout des lignes « Formation continue » (INSET d'Angers, certification de coach, Paris 2021-2022) et « Service public » (« membre de la fonction publique »).
- Retrait du sigle de l'organisme national de formation, jugé trop précis.

## 2026-11-24 — Refonte de l'accueil
- Accueil resserré (≈ 3 écrans au lieu de 12) : nom et portrait en haut, axes, publications en bibliographie (Présentation, PDF, Citer), travaux en cours, ressources, parcours, contact.
- Fiches de droit pénal déplacées sur leur propre page (`fiches/`, `en/fact-sheets/`, `es/fichas/`, `ar/fiches/`).
- Style sobre : fond blanc, polices intégrées (Source Serif 4, Inter, Noto Naskh Arabic), plus de numérotation ni d'animations.
- Parcours validé : Sciences Po Toulouse 2007 ; expérience du conseil au sein de Cyclad Consulting ; formateur en management et gestion de projet ; Cross Borders ; presse.
- Refusé par l'auteur après avis : bandeau d'information défilant ; Framer Motion et bibliothèques de composants React.

## À faire
- DOI gratuits (Zenodo) pour les 4 études : nécessite que l'auteur crée son compte Zenodo.
- Profil Google Scholar à relier depuis l'accueil quand il existera.
