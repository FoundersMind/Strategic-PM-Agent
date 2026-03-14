from __future__ import annotations

from typing import Optional

from fastapi import Header


async def get_api_key(x_api_key: Optional[str] = Header(default=None, alias="X-API-Key")) -> None:
    """Placeholder for API key validation.

    For now this does not enforce authentication but it captures the header
    so that validation logic can be added without changing route signatures.
    """

    # In a hardened deployment, compare x_api_key with a configured secret here.
    return None

