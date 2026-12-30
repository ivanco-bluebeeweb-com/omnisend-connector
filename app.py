"""Extension declaration, capabilities, health check for Omnisend Connector."""
from __future__ import annotations
import json
from imperal_sdk import ChatExtension, Extension

ext = Extension(
    "omnisend-connector",
    version="0.1.0",
    display_name="Omnisend",
    icon="icon.svg",
    capabilities=["omnisend:manage"],
    description="Official Imperal connector for Omnisend (C30. Email Marketing & Newsletter). Manage operations securely."
)

chat = ChatExtension(ext)

@ext.health_check
async def health_check(ctx) -> dict:
    raw = await ctx.secrets.get("omnisend_connections")
    try:
        count = len(json.loads(raw)) if raw else 0
    except Exception:
        count = 0
    return {
        "healthy": True,
        "detail": f"{count} Omnisend connection(s) configured." if count else "Not connected yet."
    }

# Declared secrets (SDK 6.21.0 manifest parity)
ext.secret(
    name='omnisend_connector_connections',
    description='Stored encrypted connections and credentials for omnisend-connector',
    required=False,
)
