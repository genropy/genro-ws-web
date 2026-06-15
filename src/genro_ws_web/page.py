# Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0
"""WsLivePage — HtmlBuilder base for the live pages.

A live page builds CONTENT only: the shell (resource links, the
``mainWindow`` div, the GenroClient bootstrap) is the fixed startup
page the HTTP route serves, the same for every page. The page's
``main(root)`` populates the source that the ``main`` WSX call renders
into the main div; later mutations travel as patches.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from genro_builders.builder import element
from genro_builders.contrib.html import HtmlBuilder

from .resources import WsResources


class _NodeAccessor:
    """Subscript access to source nodes by id: ``page.node["page"]``."""

    def __init__(self, builder: WsLivePage) -> None:
        self.builder = builder

    def __getitem__(self, node_id: str) -> Any:
        return self.builder.node_by_id(node_id)


class WsHtmlBuilder(HtmlBuilder):
    """The ws dialect: HtmlBuilder plus the web-component citizens."""

    def custom_require_sub_tag_validation(self, node: Any) -> bool:
        """A web component is opaque to the HTML containment grammar:
        a custom element may sit anywhere (the dash in the tag is the
        platform's own escape hatch), so placement is the caller's
        responsibility — the same rationale as components (CMP.5)."""
        return not node._get_meta("webcomponent")


def webcomponent(
    tag: str | None = None,
    sub_tags: str | tuple[str, ...] = "",
    **extra_meta: Any,
) -> Callable:
    """Declare a web-component-backed element. Sugar over ``@element``:
    derives the custom-element tag from the method name (``gnr-<name>``,
    lowercased — a camelCase name folds to one word) and marks the node
    ``webcomponent`` so the dialect exempts it from HTML containment
    (CMP.5). ``tag`` overrides the derived name; ``sub_tags`` opens it
    to children (slots)."""
    def decorator(func: Callable) -> Any:
        render_tag = f"gnr-{(tag or func.__name__).lower()}"
        meta = {"webcomponent": True, "render_tag": render_tag, **extra_meta}
        return element(sub_tags=sub_tags, _meta=meta)(func)
    return decorator


class WsLivePage(WsHtmlBuilder, WsResources):
    """HtmlBuilder for live content. Subclass and override ``main``.

    Inherits the kernel client assets from ``WsResources`` (the page's
    ``*_requires`` are collected along its MRO to build the shell)."""

    #: a page that needs the legacy db declares it: the app drops it
    #: from the registry when no instance is configured.
    requires_db = False

    #: per-page override of the field label position; None inherits the
    #: app default (``WsLiveApp.label_side``).
    label_side = None

    #: the WsConnection this live page belongs to (identity chain:
    #: page -> connection -> avatar). None on headless renders.
    connection = None

    def set_data(self, path: str, value: Any) -> None:
        """Shortcut for ``self.data.set_item(path, value)``."""
        self.data.set_item(path, value)

    @property
    def application(self) -> Any:
        """The application this page's handler is mounted on."""
        return self.handler.application

    def db_access(self) -> Any:
        """The page's db unit of work: ``with self.db_access() as db:``.

        Rides the application's command cycle with THIS page's
        connection: env from the avatar in, exit guards and close out.
        Commit is the author's duty — end your writes with
        ``db.commit()``.
        """
        return self.application.db_access(connection=self.connection)

    @property
    def node(self) -> _NodeAccessor:
        """Subscript accessor: ``page.node["page"]`` -> source node by id."""
        return _NodeAccessor(self)
