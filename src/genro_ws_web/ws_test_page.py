# Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0
"""WsTestPage — the gallery base for the workshop pages.

A workshop page is a class of ``example_*`` methods: the base discovers
them and lays out ONE card per method — the method name (underscores to
spaces) is the title, its docstring the description, and the method
builds the live sub-example into the card body. Each card gets its own
datapath (the method name), so the sub-examples never share state.

Subclass it, mix the widget collections you need, and write the
examples::

    class Page(WsTestPage, TextBoxCollection):
        def example_basic(self, pane):
            '''Plain text bound to a pointer.'''
            pane.textbox(value="^.name", placeholder="Your name")
"""
from __future__ import annotations

from genro_ws_web.page import WsLivePage


class WsTestPage(WsLivePage):
    """Gallery base: every ``example_*`` method renders as a card."""

    def _examples(self) -> list[str]:
        """The ``example_*`` method names, in name order."""
        return sorted(
            name for name in dir(self)
            if name.startswith("example_") and callable(getattr(self, name))
        )

    def main(self, root):
        for name in self._examples():
            method = getattr(self, name)
            card = root.div(margin="0 0 16px", border="1px solid #D8D8DC",
                            border_radius="8px", overflow="hidden")
            card.div(name[len("example_"):].replace("_", " "),
                     background="#F2F2F7", padding="6px 12px",
                     font_weight="600", border_bottom="1px solid #D8D8DC")
            doc = (method.__doc__ or "").strip()
            if doc:
                card.div(doc, padding="6px 12px", color="#656567",
                         font_size="0.85em")
            method(card.div(padding="12px", datapath=name))
