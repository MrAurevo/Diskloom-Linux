# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations
from suite_common.i18n_base import set_language as _set, language as _lang, t as _t

_STRINGS: dict[str, dict[str, str]] = {
    "page_disk": {"fr": "Disque", "en": "Disk"},
    "page_libraries": {"fr": "Bibliothèques", "en": "Libraries"},
    "page_duplicates": {"fr": "Doublons", "en": "Duplicates"},
    "disk_intro": {
        "fr": "Taille installée par jeu Steam (common + compatdata), toutes bibliothèques montées.",
        "en": "Installed size per Steam game (common + compatdata), all mounted libraries.",
    },
    "libraries_intro": {
        "fr": "Dossiers Steam lus depuis libraryfolders.vdf. Monte les disques amovibles (/run/media, /mnt) avant d'actualiser.",
        "en": "Steam folders from libraryfolders.vdf. Mount removable drives (/run/media, /mnt) before refresh.",
    },
    "library_row": {
        "fr": "{games} jeux — {size}",
        "en": "{games} games — {size}",
    },
    "open_steam": {"fr": "Ouvrir", "en": "Open"},
    "duplicates_intro": {
        "fr": "Jeux présents dans plusieurs bibliothèques Steam (Huskline).",
        "en": "Games installed in multiple Steam libraries (Huskline).",
    },
    "no_duplicates": {"fr": "Aucun doublon détecté.", "en": "No duplicates detected."},
    "disk_hint": {"fr": "Cliquez sur Scanner.", "en": "Click Scan."},
    "scan": {"fr": "Scanner", "en": "Scan"},
    "scanning": {"fr": "Analyse en cours…", "en": "Scanning…"},
    "no_games": {"fr": "Aucun jeu trouvé.", "en": "No games found."},
    "total": {"fr": "Total : {size}", "en": "Total: {size}"},
    "refresh": {"fr": "Actualiser", "en": "Refresh"},
}


def set_language(lang: str) -> None:
    _set(lang)


def language() -> str:
    return _lang()


def t(key: str, **kwargs: object) -> str:
    code = _lang()
    entry = _STRINGS.get(key, {})
    if entry:
        text = entry.get(code) or entry.get("fr") or key
        return text.format(**kwargs) if kwargs else text
    return _t(key, **kwargs)
