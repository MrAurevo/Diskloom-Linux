# Audit — Diskloom-Linux

Dépôt autonome tiré de `apps/diskloom` du monorepo `linux-flatpak-suite` (branche
`verif/linux-audit`, 2026-12-13) avec son historique (`git subtree split`). Le code partagé
(`infra/suite_common`) et le kit Uni-UI (`ui_kit/`) sont copiés dans le dépôt.

## Changements à la séparation

- `suite_common/` copié depuis `infra/suite_common` ; le manifest ne référence plus `../../infra`.
- Vérification des mises à jour (opt-in, désactivée par défaut) : cible `Mr-Aurevo-X/Diskloom-Linux` (au lieu de
  `linux-flatpak-releases`). Tant que le dépôt est privé ou sans release, le bouton affiche
  « Aucune release publiée pour le moment » ; la vérification au démarrage reste silencieuse.
- Tests de `suite_common` (mises à jour, VDF Steam) copiés dans `tests/`.
- Fichiers légaux GPL-3.0-or-later (LICENSE, LICENSE.fr.md, NOTICE, PRIVACY, SECURITY, TERMS,
  THIRD_PARTY_NOTICES, TRADEMARK) adaptés à l'app ; README en anglais.
- `packaging/build-flatpak.sh` produit `dist/io.github.mraurevox.diskloom.flatpak` ;
  `packaging/RELEASE_NOTES.md` : notes de la release en anglais.
- App-id inchangé (`io.github.mraurevox.diskloom`), chemins de configuration inchangés
  (`~/.var/app/…/config/Mr-Aurevo-X/linux-flatpak-suite/diskloom/`) : les données existantes restent.
- Publié le 2026-12-13 avec l'accord de l'utilisateur : dépôt public `Mr-Aurevo-X/Diskloom-Linux`, release `v1.2.0` (bundle Flatpak GNOME 51 uniquement). Aucun autre réglage GitHub modifié.

## Audit de la suite — Diskloom — espace disque par jeu

**Vérifié** : 3 pages (Jeux, Bibliothèques, Doublons) ; bibliothèque factice + bibliothèque non montée signalée.

**Corrigé** : exception du scan → roue infinie ; `dir_size` renvoyait 0 pour tout un dossier dès une entrée illisible et comptait les liens symboliques.

**Reste** : page Bibliothèques calcule les tailles dans le fil GTK à la construction ; pas de garde contre deux scans simultanés.
