# Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0
"""Client resources: the kernel (genro.js, ws_live.css) and the
web-component collections (``components/``) — folders of py + js + css
served by the ``/_server/resource`` endpoint and imported as ordinary
modules."""
from __future__ import annotations


class WsResources:
    """Kernel client assets, declared next to where they live (this
    package): the resource resolver derives each file's path from the
    declaring class's module folder, so the kernel sits here in
    ``resources/`` while pages inherit the requirement."""

    css_requires = ("ws_live.css",)
    js_requires = ("genro.js", "lib/container.js")

