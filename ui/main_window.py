# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from gi.repository import Adw, Gtk

from suite_common.window_base import BaseMainWindow
from ui.pages.disk_page import DiskPage
from ui.pages.libraries_page import DuplicatesPage, LibrariesPage


class MainWindow(BaseMainWindow):
    def __init__(self, application: Adw.Application) -> None:
        super().__init__(
            application,
            default_page="disk",
            nav_items=[
                ("disk", "page_disk"),
                ("libraries", "page_libraries"),
                ("duplicates", "page_duplicates"),
            ],
            page_factory=self._factory,
        )

    def _factory(self, key: str) -> Gtk.Widget:
        if key == "disk":
            return DiskPage(self)
        if key == "libraries":
            return LibrariesPage(self)
        if key == "duplicates":
            return DuplicatesPage(self)
        raise KeyError(key)
