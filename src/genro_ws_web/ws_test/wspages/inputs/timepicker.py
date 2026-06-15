# Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0
"""Timepicker — the time input web component, by example."""
from __future__ import annotations

from genro_ws_web.resources.components.inputs import InputsCollection
from genro_ws_web.ws_test_page import WsTestPage

PAGE_TITLE = "Time picker"


class Page(WsTestPage, InputsCollection):
    """The ``<gnr-timepicker>`` web component."""

    def setup(self, data):
        self.set_data("example_bound.at", "09:30")

    def example_bound(self, pane):
        """A time bound to a pointer."""
        pane.timeTextBox(value="^.at")
