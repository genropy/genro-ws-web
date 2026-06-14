# Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0
"""Index: the page with the navigation tree.

The instance menu (``self.application.menu``) becomes a TREE on the
left: a branch per folder, a leaf per page. A double click plants a
LIVE tab in the container on the right — an iframe per page, each with
its own websocket connection, never reloaded on tab switch
(attribute-only morph).
"""

from __future__ import annotations

from genro_bag import Bag

from ..page import WsLivePage
from ..resources.components.frameindex import FrameIndexCollection
from ..resources.components.tree import TreeCollection
from ..widgets import HtmlContainersBase

PAGE_TITLE = "genro-ws-web demos"

class Page(WsLivePage, FrameIndexCollection, TreeCollection, HtmlContainersBase):
    """The application shell (frameindex) — skeleton."""

    def setup(self, data):
        store = Bag()
        self._menu_store(self.application.menu, store)
        self.set_data("shell.pages", store)

    def _menu_store(self, menu, store):
        """Build the tree store from the resolved instance menu (forcing
        the lazy folder resolvers): branches become sub-Bags, webpages
        become leaves carrying their ``page`` key."""
        for i, node in enumerate(menu):
            attr = node.attr
            caption = attr.get("label") or node.label
            label = f"n{i}"
            if attr.get("tag") == "webpage":
                store.set_item(label, None, caption=caption,
                               page=attr.get("filepath"))
            else:
                child = Bag()
                value = node.value
                if isinstance(value, Bag):
                    self._menu_store(value, child)
                store.set_item(label, child, caption=caption,
                               file_ext="directory")

    def main(self, root):
        # The application shell; the regions are filled by the frame_*
        # hooks below.
        root.frameIndex()

    def frame_sidebar(self, pane):
        """Sidebar body: the navigation tree over shell.pages."""
        box = pane.div(datapath="shell")
        box.tree(wid="shell", store="^.pages",
                 label_attribute="caption",
                 dblclick_fire="shell.open_page")

    def frame_content(self, pane):
        """Content: the page stack. A double click on a tree row fires
        open_page, which plants a live iframe tab here."""
        box = pane.div(datapath="shell", height="100%")
        self._shell_tabs = box.tabContainer(selected_page="^.current")
        box.dataController(func="open_page", trigger="^.open_page")

    # -------------------------------------------------------- data logic
    @staticmethod
    def open_page(node, trigger=None):
        """A dblclick fired a tree row: PAGE rows open a live tab.

        One live iframe per page (key = the page key: reopening just
        refocuses); group rows carry no ``page`` attr and fall through.
        """
        if not trigger:
            return
        page_key = node.GET(f"{trigger}?page")
        if not page_key:
            return
        shell = node.builder
        token = shell._shell_tabs.attr.get("node_id")
        if page_key not in shell.tab_keys(token):
            pane = shell.tab(shell._shell_tabs,
                             node.GET(f"{trigger}?caption"), key=page_key,
                             closable=True)
            pane.iframe(src=page_key, width="100%",
                        height="calc(100vh - 160px)", border="0")
        node.SET("shell.current", page_key)
