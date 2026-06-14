# Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0
"""WsPackage — the manifest of a ws-web package.

A package is a pip distribution that contributes pages (and, later, a
menu and dedicated resources) to a ws-web application. Its manifest is a
``class Package(WsPackage)`` in the package's ``main.py`` — the refounded
GenroPy package ``main.py`` (``GnrDboPackage``) without the db legacy:
identity (``config_attributes``), dependencies (``required_packages``)
and page discovery (``discover`` over the package's own ``wspages/``).

The app holds an ordered list of packages (the refounded instanceconfig);
for each one it instantiates this manifest and asks it for its identity
and its pages.
"""

from __future__ import annotations

import importlib
import pkgutil
from typing import Any

from .page import WsLivePage


class WsPackage:
    """Base manifest. Subclasses override ``config_attributes`` (with a ``key``)."""

    def config_attributes(self) -> dict[str, Any]:
        """The package identity: ``key`` (required), ``name_short``, ``name_long``…"""
        raise NotImplementedError

    def required_packages(self) -> list[str]:
        """Keys of the packages this one depends on (default: none)."""
        return []

    @property
    def key(self) -> str:
        """The package's short key — the name menus and the chain use."""
        return self.config_attributes()["key"]

    def discover(self) -> dict[str, tuple[str, type[WsLivePage]]]:
        """Scan the package's ``wspages/`` → ``{page key: (title, Page)}``.

        A module qualifies when it exposes a ``Page`` that subclasses
        ``WsLivePage``; the title is the module's ``PAGE_TITLE`` (falling
        back to the module name). Sorted by key.
        """
        root = type(self).__module__.rsplit(".", 1)[0]
        wspages = importlib.import_module(f"{root}.wspages")
        found: dict[str, tuple[str, type[WsLivePage]]] = {}
        for info in pkgutil.iter_modules(wspages.__path__):
            module = importlib.import_module(f"{wspages.__name__}.{info.name}")
            page: Any = getattr(module, "Page", None)
            if isinstance(page, type) and issubclass(page, WsLivePage):
                title = getattr(module, "PAGE_TITLE", info.name)
                found[info.name] = (title, page)
        return dict(sorted(found.items()))
