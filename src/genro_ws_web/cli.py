# Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0
"""``genro-ws-live`` — start the demo server.

Wires an ``AsgiServer`` with a single ``WsLiveApp`` mounted under the
``ws_live`` prefix and runs it. A page is served at
``http://<host>:<port>/ws_live/page/<key>`` (e.g. ``.../page/colorpicker``):
the HTTP response is the fixed startup page (same for every key); the
content arrives over the WebSocket (``main``), later mutations as patches.
"""

from __future__ import annotations

import argparse
import webbrowser
from pathlib import Path

from .application import WsLiveApp

MOUNT_NAME = "ws_live"


def main() -> None:
    """Entry point for the ``genro-ws-live`` console script."""
    parser = argparse.ArgumentParser(
        prog="genro-ws-live",
        description="Serve the genro-ws-web demo pages.",
    )
    parser.add_argument(
        "--host", default="localhost", help="Bind host (default: localhost)",
    )
    parser.add_argument(
        "--port", type=int, default=8000, help="Bind port (default: 8000)",
    )
    parser.add_argument(
        "--page", default="index", help="Page to open (default: index)",
    )
    parser.add_argument(
        "--instance", default="",
        help="Legacy GenroPy instance to wire (enables the db pages).",
    )
    parser.add_argument(
        "--open", action="store_true",
        help="Open the page in the default browser after start.",
    )
    args = parser.parse_args()

    from genro_asgi import AsgiServer

    # The server boots from a config.py recipe (host/port are constructor
    # overrides); the app is mounted programmatically because ``instance``
    # comes from the command line. With a single named app the server root
    # already redirects to it (ServerApplication.main_app_target).
    config_path = Path(__file__).parent / "server_config.py"
    server = AsgiServer(config_path, host=args.host, port=args.port)
    server.mount(MOUNT_NAME, WsLiveApp(instance=args.instance))

    url = f"http://{args.host}:{args.port}/{MOUNT_NAME}/page/{args.page}"
    print(f"genro-ws-live serving on {url}")
    print("Press Ctrl+C to stop.")

    if args.open:
        webbrowser.open(url)

    server.run()


if __name__ == "__main__":
    main()
