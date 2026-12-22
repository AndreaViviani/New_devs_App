from fastapi import APIRouter, Depends, HTTPException
from typing import Dict, Any
from app.services.properties import list_properties
from app.core.auth import authenticate_request as get_current_user

router = APIRouter()

@router.get("/properties")
async def get_properties(
    current_user: dict = Depends(get_current_user)
) -> Dict[str, Any]:

    # The tenant always comes from the authenticated user, never from the request
    tenant_id = getattr(current_user, "tenant_id", None)
    if not tenant_id:
        raise HTTPException(status_code=403, detail="No tenant associated with this user")

    items = await list_properties(tenant_id)

    return {"items": items, "total": len(items)}
