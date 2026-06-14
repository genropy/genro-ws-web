# Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0
"""MenuBuilder — the menu grammar for ws-web (a genro-builders dialect).

The menu is a tree of navigation nodes, refounded from the legacy
``gnr/web/gnrmenu.py`` (``MenuStruct``): the element NAMES and PARAMETERS
are the legacy contract (the oracle), the implementation is new —
declarative ``@element`` on the builder infrastructure, not the legacy
``GnrStructData``.

A package declares its menu by building this grammar (a ``menu.py`` with
a ``main(self, root)``): only ``branch`` nests statically; the leaves
point to a page; the other *branch* nodes are DYNAMIC — they declare
intent, and a resolver expands them at runtime (a table's rows, a
package's own menu, a folder's pages, the lookup tables). The source
tree IS the menu. The resolution layer (URL building, permission
filtering by ``tags``, the lazy resolvers, the db) is later and
web-specific; this module only declares the vocabulary.
"""

from __future__ import annotations

import importlib
import os

from genro_bag import Bag
from genro_bag.resolver import BagResolver
from genro_builders.builder import BuilderBase, element

#: every menu item a ``branch`` (or the root) may contain
_MENU_ITEMS = (
    "branch,webpage,thpage,lookups,lookupPage,lookupBranch,"
    "directoryBranch,dashboardBranch,packageBranch,tableBranch"
)


class MenuElements:
    """Menu grammar mixin. Legacy names/params (``gnrmenu.py``) as oracle."""

    # ------------------------------------------------------------------
    # static container — the only node the author nests by hand
    # ------------------------------------------------------------------

    @element(sub_tags=_MENU_ITEMS)
    def branch(self):
        """A submenu node; nests other menu items.

        kwargs: ``label`` (shown), ``tags`` (auth), ``basepath``, ``pkg``.
        """
        ...

    # ------------------------------------------------------------------
    # leaves — open one page
    # ------------------------------------------------------------------

    @element(sub_tags="")
    def webpage(self):
        """A leaf opening a wspage.

        kwargs: ``label``, ``filepath`` (page path), ``tags``, ``multipage``.
        """
        ...

    @element(sub_tags="")
    def thpage(self):
        """A leaf opening a table page — a list with double-click → edit
        (the TableHandler pattern; implementation deferred).

        kwargs: ``label``, ``table`` (``pkg.table``), ``tags``, ``multipage``.
        """
        ...

    @element(sub_tags="")
    def lookupPage(self):
        """A leaf opening the lookup editor of one table.

        kwargs: ``label``, ``table`` (``pkg.table``), ``tags``.
        """
        ...

    # ------------------------------------------------------------------
    # dynamic branches — declared here, expanded by a resolver later
    # ------------------------------------------------------------------

    @element(sub_tags="")
    def lookups(self):
        """Shortcut that resolves to a ``lookupBranch`` or a
        ``lookupPage`` per ``lookup_manager`` (legacy ``checkLegacyNode``).

        kwargs: ``label``, ``lookup_manager`` (``True`` = all packages,
        ``pkg`` or ``pkg.table``), ``tags``.
        """
        ...

    @element(sub_tags="")
    def lookupBranch(self):
        """A branch of the lookup tables of a package (or ``pkg='*'`` for
        every package); expanded into ``lookupPage`` leaves by a resolver.

        kwargs: ``label``, ``pkg``, ``tables`` (csv), ``tags``.
        """
        ...

    @element(sub_tags="")
    def directoryBranch(self):
        """A branch that lazily auto-discovers a package ``wspages``
        folder: a sub-branch per subfolder, a ``webpage`` per module.

        kwargs: ``label``, ``folder``, ``pkg``, ``tags``.
        """
        ...

    @element(sub_tags="")
    def packageBranch(self):
        """A branch that loads another package's own menu (``pkg='*'`` =
        every package but this one); expanded by a resolver.

        kwargs: ``label``, ``pkg``, ``subMenu`` (branch method), ``tags``.
        """
        ...

    @element(sub_tags="")
    def dashboardBranch(self):
        """A branch built from a package's dashboard definition.

        kwargs: ``label``, ``pkg``, ``code``, ``cacheTime``, ``tags``.
        """
        ...

    @element(sub_tags="")
    def tableBranch(self):
        """A branch whose children are a table's records (one menu line
        per row), expanded by a resolver; ``branchPage`` opens each row
        in place.

        kwargs: ``label``, ``table``, ``branchMethod``, ``branchId``,
        ``webpage``, ``branchPage``, ``caption_field``, ``cacheTime``,
        ``tags``.
        """
        ...


class MenuBuilder(BuilderBase, MenuElements):
    """The menu dialect. Grammar only — the source tree is the menu.

    The inherited ``renderer_xml`` / ``renderer_yaml`` already serialize
    the tree for inspection; a navigable-structure renderer (URLs,
    permissions, the lazy resolvers) is a later layer.
    """

    _name = "menu"


class DirectoryMenuResolver(BagResolver):
    """Mount a ``wspages`` folder as a lazy menu subtree.

    A copy of the legacy ``gnrmenu.DirectoryMenuResolver`` on a genro-bag
    ``BagResolver``: a ``.py`` becomes a ``webpage`` leaf (``filepath`` =
    the page key, the folder-relative path without extension); a subfolder
    becomes a nested ``DirectoryMenuResolver`` (recursive, lazy);
    ``__pycache__`` and ``_*`` are skipped. The label is the basename,
    underscores to spaces, title-cased (the legacy ``cleanbasename`` →
    ``.title()``).
    """

    class_args = ["path", "relocate"]
    class_kwargs = {"cache_time": 0, "read_only": True}

    def load(self):
        result = Bag()
        try:
            entries = sorted(os.listdir(self.kw["path"]))
        except OSError:
            entries = []
        for name in entries:
            if name.startswith((".", "_")):
                continue
            full = os.path.join(self.kw["path"], name)
            rel = os.path.join(self.kw["relocate"], name)
            if os.path.isdir(full):
                result.set_item(
                    name, None, resolver=DirectoryMenuResolver(full, rel),
                    tag="directoryBranch",
                    label=name.replace("_", " ").title(),
                )
            elif name.endswith(".py"):
                base = name[:-3]
                result.set_item(
                    base, None, tag="webpage",
                    label=base.replace("_", " ").title(),
                    filepath=rel[:-3],
                )
        return result


def resolve_menu(source, base_path=None, relocate=""):
    """Walk a built menu source into a navigable Bag.

    - ``branch`` recurses into a sub-Bag;
    - ``directoryBranch`` gets a ``DirectoryMenuResolver`` on
      ``base_path``/its ``folder`` (lazy auto-discovery; needs a
      ``base_path``);
    - ``packageBranch`` loads the named package's ``menu.py``, builds it
      and grafts its resolved source (the legacy ``PackageMenuResolver``,
      eager for now);
    - every other node (``webpage``, ``thpage``, the remaining dynamic
      branches) is copied as a leaf.

    ``base_path`` is the package's ``wspages`` folder; page keys are
    relative to it. Each node carries its element name as a ``tag``
    attribute for the consumer.
    """
    result = Bag()
    for node in source:
        attr = dict(node.attr)
        tag = node.node_tag
        if tag == "directoryBranch":
            if base_path is None:
                raise ValueError("directoryBranch needs a base_path")
            folder = attr.get("folder") or ""
            path = os.path.join(base_path, folder) if folder else base_path
            rel = os.path.join(relocate, folder) if folder else relocate
            result.set_item(
                node.label, None, tag=tag,
                resolver=DirectoryMenuResolver(path, rel), **attr,
            )
        elif tag == "packageBranch":
            pkg_source, pkg_base = _load_package_menu(attr["pkg"])
            resolved = resolve_menu(pkg_source, pkg_base)
            # legacy flatten (nodeType_packageBranch): a single-root
            # package menu lifts its content under the package node, so
            # there is no redundant wrapper level.
            if len(resolved) == 1:
                inner = resolved.nodes[0].value
                if isinstance(inner, Bag):
                    resolved = inner
            result.set_item(node.label, resolved, tag=tag, **attr)
        elif tag == "branch":
            result.set_item(
                node.label, resolve_menu(node.value, base_path, relocate),
                tag=tag, **attr,
            )
        else:
            result.set_item(node.label, None, tag=tag, **attr)
    return result


def _load_package_menu(pkg):
    """Build a package's menu, return ``(its source, its wspages path)``.

    Bridge convention while the packages still live under ``genro_ws_web``:
    key ``demo`` → module ``genro_ws_web.demo`` with ``menu.Menu`` and a
    ``wspages`` folder. The real registry (the package chain declared by
    the AppConfigBuilder) will replace this lookup.
    """
    pkg_module = importlib.import_module(f"genro_ws_web.{pkg}")
    menu_module = importlib.import_module(f"genro_ws_web.{pkg}.menu")
    builder = menu_module.Menu()
    builder.create()
    base = os.path.join(os.path.dirname(pkg_module.__file__), "wspages")
    return builder.source, base


if __name__ == "__main__":
    class _DemoMenu(MenuBuilder):
        def main(self, root):
            adm = root.branch(label="!!Administration", tags="admin")
            adm.thpage(label="!!Users", table="adm.user")
            adm.webpage(label="!!Preferences", filepath="/adm/user_preference")
            adm.lookupBranch(label="!!Utility tables", pkg="adm")
            adm.lookupPage(label="!!Countries", table="adm.country")
            adm.lookups(label="!!Lookups", lookup_manager=True)
            adm.tableBranch(label="!!Projects", table="prj.project",
                            branchPage=True, caption_field="name")
            adm.dashboardBranch(label="!!Dashboards", pkg="biz")
            root.packageBranch(label="!!Other packages", pkg="*")
            root.directoryBranch(label="Workshop", folder="html", pkg="ws_test")

    menu = _DemoMenu()
    menu.set_render_target("menu.xml")
    menu.create()
    menu.render(pretty=True)
    print(menu.rendered_target)
