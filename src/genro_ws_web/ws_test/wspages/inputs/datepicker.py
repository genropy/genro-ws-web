# Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0
"""Datepicker — the date input web component, by example."""
from __future__ import annotations

from genro_ws_web.resources.components.inputs import InputsCollection
from genro_ws_web.ws_test_page import WsTestPage

PAGE_TITLE = "Date picker"


class Page(WsTestPage, InputsCollection):
    """The ``<gnr-datepicker>`` web component."""

    def setup(self, data):
        self.set_data("example_bound.born", "2020-01-15")

    def example_bound(self, pane):
        """A date bound to a pointer."""
        pane.dateTextBox(value="^.born")

    def example_empty(self, pane):
        """An empty date picker."""
        pane.dateTextBox()
