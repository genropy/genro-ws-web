# Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0
"""inputs — the text-like input widgets as web components.

A family sharing ONE base custom element (``GnrInput`` in ``inputs.js``):
each widget is one grammar tag (``<gnr-textbox>``, ``<gnr-datetextbox>``,
…) backed by a shadow-DOM ``<input type=…>`` speaking the native input
contract (a ``value`` property and composed ``input`` events), so the
kernel binds them like any input. The base holds the common machinery
(shadow, ``value`` property, ``value``/``placeholder`` observation, focus
sovereignty); each widget only sets its input ``type``.

Names follow the legacy dijit grammar (the migration oracle): ``textBox``,
``numberTextBox``, ``dateTextBox``, ``timeTextBox``, ``horizontalSlider``.
``passwordbox`` has no dijit twin (legacy did password via ``textBox``).
"""
from __future__ import annotations

from genro_ws_web import webcomponent


class InputsCollection:
    """Text-like input web components. Mix into a WsLivePage."""

    js_requires = ("inputs.js",)

    @webcomponent()
    def textBox(self):
        """A text input; ``value`` rides the pointer, ``placeholder`` the ghost."""

    @webcomponent()
    def passwordbox(self):
        """A password input."""

    @webcomponent()
    def numberTextBox(self):
        """A numeric input."""

    @webcomponent()
    def dateTextBox(self):
        """A date input."""

    @webcomponent()
    def timeTextBox(self):
        """A time input."""

    @webcomponent()
    def horizontalSlider(self):
        """A range slider."""

    @webcomponent()
    def checkbox(self):
        """A checkbox; ``checked`` rides the pointer, ``html_label`` is the
        caption beside the box, ``lbl`` the external (formlet) label."""
