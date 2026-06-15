# Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0
"""Web-component textbox: a text input as a custom element.

ONE grammar element rendered as ``<gnr-textbox>``; the custom element
(shadow DOM around a native text input) speaks the input contract and
the kernel binds it like any input: value up on ``input`` events,
attribute patches down by id. Type in the box and the echo follows.
"""
from __future__ import annotations

from genro_ws_web.page import WsLivePage
from genro_ws_web.resources.components.inputs import InputsCollection

PAGE_TITLE = "Textbox web component"


class Page(WsLivePage, InputsCollection):
    """A ``<gnr-textbox>`` whose value echoes live below."""

    def setup(self, data):
        self.set_data("form.name", "Genropy")

    def main(self, root):
        pane = root.div(datapath="form")
        pane.h1("Type your name — web component")
        pane.textBox(value="^.name", placeholder="Your name")
        pane.div("^.name", font_family="monospace", margin_top="8px")
