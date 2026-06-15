# Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0
"""Checkbox — the boolean web component, by example.

The special citizen: its state is ``checked`` (a boolean), not ``value``.
It carries TWO labels: ``lbl`` (the external one of the labledBox, like
every field) and ``html_label`` (the caption beside the box).
"""
from __future__ import annotations

from genro_ws_web.resources.components.inputs import InputsCollection
from genro_ws_web.ws_test_page import WsTestPage

PAGE_TITLE = "Checkbox"


class Page(WsTestPage, InputsCollection):
    """The ``<gnr-checkbox>`` web component."""

    def setup(self, data):
        self.set_data("example_caption.active", True)
        self.set_data("example_two_labels.privacy", False)

    def example_caption(self, pane):
        """Just the inner caption (html_label), no external label."""
        pane.checkbox(checked="^.active", html_label="Active")

    def example_two_labels(self, pane):
        """External label (lbl) + inner caption (html_label) coexisting."""
        pane.checkbox(checked="^.privacy", lbl="Consenso",
                      html_label="Accetto i termini")
