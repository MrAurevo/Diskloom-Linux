# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import threading

from gi.repository import Adw, GLib, Gtk

from core import i18n
from core.disk_scan import format_entry, scan_disk_usage
from suite_common.steam_library import format_bytes


class DiskPage(Gtk.Box):
    def __init__(self, window: Adw.ApplicationWindow) -> None:
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=16)
        self._window = window
        self.set_margin_top(16)
        self.set_margin_bottom(16)
        self.set_margin_start(16)
        self.set_margin_end(16)
        self.set_vexpand(True)

        intro = Gtk.Label(label=i18n.t("disk_intro"))
        intro.set_wrap(True)
        intro.set_xalign(0)
        self.append(intro)

        scan_btn = Gtk.Button(label=i18n.t("scan"))
        scan_btn.add_css_class("suggested-action")
        scan_btn.connect("clicked", self._scan)
        self.append(scan_btn)

        self._spinner = Gtk.Spinner()
        self.append(self._spinner)

        scroll = Gtk.ScrolledWindow()
        scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        scroll.set_vexpand(True)
        self._list = Gtk.ListBox()
        self._list.add_css_class("boxed-list")
        self._list.set_selection_mode(Gtk.SelectionMode.NONE)
        scroll.set_child(self._list)
        self.append(scroll)

        self._status = Gtk.Label(label=i18n.t("disk_hint"))
        self._status.set_wrap(True)
        self._status.set_xalign(0)
        self._status.add_css_class("dim-label")
        self.append(self._status)

    def _scan(self, _btn: Gtk.Button) -> None:
        self._spinner.start()
        self._status.set_text(i18n.t("scanning"))

        def work() -> list:
            return scan_disk_usage()

        def done(entries: list) -> None:
            self._spinner.stop()
            while child := self._list.get_first_child():
                self._list.remove(child)
            if not entries:
                self._status.set_text(i18n.t("no_games"))
                return
            total = sum(e.total for e in entries)
            self._status.set_text(i18n.t("total", size=format_bytes(total)))
            for entry in entries:
                row = Adw.ActionRow(
                    title=entry.game.name,
                    subtitle=f"{format_bytes(entry.total)} — {format_entry(entry)}",
                )
                row.set_activatable(False)
                self._list.append(row)

        def thread_main() -> None:
            try:
                entries = work()
            except Exception as exc:  # noqa: BLE001 — never leave the spinner running
                GLib.idle_add(self._spinner.stop)
                GLib.idle_add(self._status.set_text, str(exc))
                return
            GLib.idle_add(done, entries)

        threading.Thread(target=thread_main, daemon=True).start()
