# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from suite_common.steam_library import SteamGame, dir_size, format_bytes, list_steam_games


@dataclass(frozen=True)
class DiskEntry:
    game: SteamGame
    install_size: int
    compat_size: int

    @property
    def total(self) -> int:
        return self.install_size + self.compat_size


def scan_disk_usage() -> list[DiskEntry]:
    entries: list[DiskEntry] = []
    for game in list_steam_games():
        install_size = dir_size(game.install_dir) if game.install_dir else 0
        compat_size = dir_size(game.compatdata_dir) if game.compatdata_dir else 0
        if install_size or compat_size:
            entries.append(DiskEntry(game, install_size, compat_size))
    return sorted(entries, key=lambda e: e.total, reverse=True)


def format_entry(entry: DiskEntry) -> str:
    parts = []
    if entry.install_size:
        parts.append(f"install {format_bytes(entry.install_size)}")
    if entry.compat_size:
        parts.append(f"proton {format_bytes(entry.compat_size)}")
    return " + ".join(parts) if parts else "0 B"
