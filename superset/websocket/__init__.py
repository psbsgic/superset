"""Realtime websocket transport: channel identity + connection tokens.

One general, feature-agnostic push transport: charts, list views, and future
consumers all share the same channel/JWT handshake against the
``superset-websocket`` server rather than each defining its own.
"""
