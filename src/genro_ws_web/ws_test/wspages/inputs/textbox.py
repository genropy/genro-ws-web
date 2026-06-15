# Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0
"""Textbox — the text input web component, by example."""
from __future__ import annotations

from genro_ws_web.resources.components.inputs import InputsCollection
from genro_ws_web.ws_test_page import WsTestPage

PAGE_TITLE = "Textbox"


class Page(WsTestPage, InputsCollection):
    """The ``<gnr-textbox>`` web component in its variants."""

    def setup(self, data):
        self.set_data("example_bound.name", "Genropy")
        self.set_data("example_labeled.city", "Genova")
        self.set_data("example_app_default.region", "Liguria")

    def example_bound(self, pane):
        """Bound to a pointer: type and it writes back live."""
        pane.textBox(value="^.name", placeholder="Your name")

    def example_ghost(self, pane):
        """Empty field showing only a ghost placeholder."""
        pane.textBox(placeholder="Type here…")

    def example_labeled(self, pane):
        """Explicit side on the field: label on the left."""
        pane.textBox(value="^.city", lbl="City", side="left")

    def example_app_default(self, pane):
        """No side, no formlet: the label inherits the app default."""
        pane.textBox(value="^.region", lbl="Region")
