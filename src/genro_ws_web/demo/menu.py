# Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0
"""Menu of the demo package — the auto-discovery case.

A single ``directoryBranch`` mounts the package's ``wspages`` folder; at
resolution the ``DirectoryMenuResolver`` turns the folder tree into the
menu (a sub-branch per subfolder, a ``webpage`` per module). Curated
entries (explicit ``branch``/``webpage``/``thpage``) can be added here
later alongside it.
"""

from __future__ import annotations

from genro_ws_web.menu import MenuBuilder


class Menu(MenuBuilder):
    """The demo package menu."""

    def main(self, root):
        root.directoryBranch(label="!!Demo pages")
