# Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0
"""Numberbox — the numeric input web component, by example."""
from __future__ import annotations

from genro_ws_web.resources.components.inputs import InputsCollection
from genro_ws_web.ws_test_page import WsTestPage

PAGE_TITLE = "Number"


class Page(WsTestPage, InputsCollection):
    """The ``<gnr-numberbox>`` web component."""

    def setup(self, data):
        self.set_data("example_bound.qty", 42)

    def example_bound(self, pane):
        """A number bound to a pointer."""
        pane.numberTextBox(value="^.qty")
