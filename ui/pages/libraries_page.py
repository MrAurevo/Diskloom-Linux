# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from pathlib import Path

from gi.repository import Adw, Gtk

from core import i18n
from suite_common.compat import open_external_uri
from suite_common.steam_library import find_duplicate_installs, format_bytes, list_steam_libraries
from suite_common.steam_status_widget import steam_status_label


class LibrariesPage(Gtk.Box):
    def __init__(self, window: Adw.ApplicationWindow) -> None:
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=16)
        self._window = window
        self.set_margin_top(16)
        self.set_margin_bottom(16)
        self.set_margin_start(16)
        self.set_margin_end(16)
        self.set_vexpand(True)

        intro = Gtk.Label(label=i18n.t("libraries_intro"))
        intro.set_wrap(True)
        intro.set_xalign(0)
        self.append(intro)
        self.append(steam_status_label())

        refresh = Gtk.Button(label=i18n.t("refresh"))
        refresh.connect("clicked", self._refresh)
        self.append(refresh)

        scroll = Gtk.ScrolledWindow()
        scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        scroll.set_vexpand(True)
        self._list = Gtk.ListBox()
        self._list.add_css_class("boxed-list")
        self._list.set_selection_mode(Gtk.SelectionMode.NONE)
        scroll.set_child(self._list)
        self.append(scroll)

        self._refresh(None)

    def _refresh(self, _btn: Gtk.Button | None) -> None:
        while child := self._list.get_first_child():
            self._list.remove(child)
        for library in list_steam_libraries():
            subtitle = i18n.t(
                "library_row",
                games=library.game_count,
                size=format_bytes(library.used_bytes),
            )
            row = Adw.ActionRow(title=str(library.path), subtitle=subtitle)
            btn = Gtk.Button(label=i18n.t("open_steam"))
            btn.connect("clicked", self._open, library.path)
            row.add_suffix(btn)
            row.set_activatable(False)
            self._list.append(row)

    def _open(self, _btn: Gtk.Button, path: Path) -> None:
        open_external_uri(path.as_uri())


class DuplicatesPage(Gtk.Box):
    def __init__(self, window: Adw.ApplicationWindow) -> None:
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=16)
        self._window = window
        self.set_margin_top(16)
        self.set_margin_bottom(16)
        self.set_margin_start(16)
        self.set_margin_end(16)
        self.set_vexpand(True)

        intro = Gtk.Label(label=i18n.t("duplicates_intro"))
        intro.set_wrap(True)
        intro.set_xalign(0)
        self.append(intro)

        refresh = Gtk.Button(label=i18n.t("refresh"))
        refresh.connect("clicked", self._refresh)
        self.append(refresh)

        scroll = Gtk.ScrolledWindow()
        scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        scroll.set_vexpand(True)
        self._list = Gtk.ListBox()
        self._list.add_css_class("boxed-list")
        self._list.set_selection_mode(Gtk.SelectionMode.NONE)
        scroll.set_child(self._list)
        self.append(scroll)

        self._status = Gtk.Label(label="")
        self._status.set_wrap(True)
        self._status.set_xalign(0)
        self._status.add_css_class("dim-label")
        self.append(self._status)

        self._refresh(None)

    def _refresh(self, _btn: Gtk.Button | None) -> None:
        while child := self._list.get_first_child():
            self._list.remove(child)
        entries = find_duplicate_installs()
        if not entries:
            self._status.set_text(i18n.t("no_duplicates"))
            return
        self._status.set_text("")
        for app_id, name, root in entries:
            row = Adw.ActionRow(
                title=name,
                subtitle=f"AppID {app_id} — {root}",
            )
            btn = Gtk.Button(label=i18n.t("open_steam"))
            btn.connect("clicked", self._open, root)
            row.add_suffix(btn)
            row.set_activatable(False)
            self._list.append(row)

    def _open(self, _btn: Gtk.Button, path: Path) -> None:
        open_external_uri(path.as_uri())
