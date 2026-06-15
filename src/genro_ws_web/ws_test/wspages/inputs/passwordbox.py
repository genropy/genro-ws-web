# Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0
"""Passwordbox — the password input web component, by example."""
from __future__ import annotations

from genro_ws_web.resources.components.inputs import InputsCollection
from genro_ws_web.ws_test_page import WsTestPage

PAGE_TITLE = "Password"


class Page(WsTestPage, InputsCollection):
    """The ``<gnr-passwordbox>`` web component."""

    def example_basic(self, pane):
        """A masked password field."""
        pane.passwordbox(placeholder="Password")
