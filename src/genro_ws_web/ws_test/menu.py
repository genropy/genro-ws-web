# Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0
"""Menu of the workshop package — auto-discovery of the example pages.

A single ``directoryBranch`` mounts the package's ``wspages`` folder; the
``DirectoryMenuResolver`` turns the folder tree (a subfolder per widget
typology, a module per gallery) into the menu.
"""
from __future__ import annotations

from genro_ws_web.menu import MenuBuilder


class Menu(MenuBuilder):
    """The ws_test (workshop) package menu."""

    def main(self, root):
        root.directoryBranch(label="!!Workshop pages")
