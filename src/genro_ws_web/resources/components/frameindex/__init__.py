# Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0
"""frameindex — the application shell (the GenroPy frameindex refounded).

A three-level border-container frame:
- outer (headline): top TOOLBAR / center / bottom FOOTER;
- center (sidebar): left SIDEBAR / center CONTENT;
- sidebar (headline): top PANELS / center search+tree / bottom foot.

The shell is generic: a page mixes this collection and calls
``root.frameIndex()``. Each region is filled by a ``frame_*`` hook the
page overrides; the defaults are placeholders. The page-specific content
(the menu tree, the page stack, branding) lives in the page's overrides,
never here — the frame stays application-neutral.
"""
from __future__ import annotations

from genro_builders.builder import container


class FrameIndexCollection:
    """The application shell frame. Mix into a WsLivePage and override
    the ``frame_*`` hooks for the regions you fill."""

    css_requires = ("frameindex.css",)

    # ---- region hooks: a page overrides the ones it fills -------------
    def frame_top(self, pane):
        """The top toolbar (icons + page tablist)."""
        pane.span("toolbar")

    def frame_sidebar(self, pane):
        """The sidebar body (search + navigation tree)."""
        pane.span("search + tree")

    def frame_content(self, pane):
        """The content area (the page stack)."""
        pane.span("content (pages)")

    def frame_foot(self, pane):
        """The general footer (logo + utilities + user)."""
        pane.span("genro-ws-web · utilities · user")

    # ---- the frame -----------------------------------------------------
    @container("frameIndex")
    def frameIndex(self, pane):
        """The 3-level border-container shell; regions go to the hooks."""
        outer = pane.borderContainer(design="headline", height="100%")
        self.frame_top(outer.div(region="top", height="48px",
                                 class_="fi-topbar"))
        self.frame_foot(outer.div(region="bottom", height="32px",
                                  class_="fi-footer"))

        inner = outer.borderContainer(region="center", design="sidebar",
                                      min_height="0")
        sidebar = inner.borderContainer(region="left", width="300px",
                                        splitter=True, design="headline",
                                        min_width="0")
        sidebar.div(region="top", height="30px",
                    class_="fi-sidebar-head").span("panels")
        self.frame_sidebar(sidebar.div(region="center",
                                       class_="fi-sidebar-body"))
        sidebar.div(region="bottom", height="26px",
                    class_="fi-sidebar-foot").span("foot")

        self.frame_content(inner.div(region="center", class_="fi-content"))
        return outer
