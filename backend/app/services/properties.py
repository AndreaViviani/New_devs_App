from typing import Any, Dict, List

import asyncpg

from app.config import settings


async def list_properties(tenant_id: str) -> List[Dict[str, Any]]:
    """
    Returns the properties owned by the given tenant.
    """
    conn = await asyncpg.connect(settings.database_url)
    try:
        rows = await conn.fetch(
            """
            SELECT id, name, timezone
            FROM properties
            WHERE tenant_id = $1
            ORDER BY id
            """,
            tenant_id,
        )
        return [dict(row) for row in rows]
    finally:
        await conn.close()
