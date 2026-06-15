# Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0
"""Formlet — the compact field grid, label position cascading to fields."""
from __future__ import annotations

from genro_ws_web.resources.components.inputs import InputsCollection
from genro_ws_web.widgets import HtmlContainersBase
from genro_ws_web.ws_test_page import WsTestPage

PAGE_TITLE = "Formlet"


class Page(WsTestPage, InputsCollection, HtmlContainersBase):
    """A compact field grid; the label side cascades to the fields."""

    def setup(self, data):
        self.set_data("example_grid.name", "Genropy")
        self.set_data("example_grid.qty", 7)
        self.set_data("example_grid.born", "2020-01-15")
        self.set_data("example_grid.city", "Genova")

    def example_grid(self, pane):
        """Two columns, labels on top — the fields inherit lbl_side from
        the formlet (no per-field side)."""
        fb = pane.formlet(cols=2, lbl_side="top")
        fb.textBox(value="^.name", lbl="Nome")
        fb.numberTextBox(value="^.qty", lbl="Quantità")
        fb.dateTextBox(value="^.born", lbl="Data di nascita")
        fb.textBox(value="^.city", lbl="Città")
