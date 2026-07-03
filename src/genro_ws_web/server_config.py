# Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0
"""Minimal server recipe for the ``genro-ws-live`` demo CLI.

The CLI builds the ``AsgiServer`` from this recipe (the 0.6 config.py model)
and mounts the ``WsLiveApp`` programmatically: the app is not declared here
because its ``instance`` argument comes from the command line. Host and port
are constructor overrides, so the values below are only fallbacks.
"""

from genro_asgi.config import AsgiConfigBuilder


class ServerConfiguration(AsgiConfigBuilder):
    def main(self, root):
        root.server(host="localhost", port=8000)
        root.middleware(errors=True)
