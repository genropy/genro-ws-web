# Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0
"""Slider — the range input web component, by example."""
from __future__ import annotations

from genro_ws_web.resources.components.inputs import InputsCollection
from genro_ws_web.ws_test_page import WsTestPage

PAGE_TITLE = "Slider"


class Page(WsTestPage, InputsCollection):
    """The ``<gnr-slider>`` web component."""

    def setup(self, data):
        self.set_data("example_bound.level", 30)

    def example_bound(self, pane):
        """A range slider bound to a pointer."""
        pane.horizontalSlider(value="^.level")
