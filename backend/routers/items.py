from fastapi import APIRouter, HTTPException, Header
from typing import Optional, List
from models.schemas import ClothingItem, ClothingItemCreate, ClothingItemUpdate
from services.supabase_service import supabase_service

router = APIRouter()


def get_user_id(x_user_id: Optional[str] = Header(None)) -> str:
    """Get user ID from header"""
    if not x_user_id:
        raise HTTPException(status_code=401, detail="User ID required in X-User-Id header")
    return x_user_id


@router.get("/", response_model=List[ClothingItem])
async def get_items(user_id: str = Header(..., alias="X-User-Id")):
    """Get all clothing items for the authenticated user"""
    try:
        items = supabase_service.get_user_items(user_id)
        return items
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{item_id}", response_model=ClothingItem)
async def get_item(item_id: str, user_id: str = Header(..., alias="X-User-Id")):
    """Get a specific clothing item"""
    item = supabase_service.get_item(item_id, user_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.post("/", response_model=ClothingItem)
async def create_item(item: ClothingItemCreate, user_id: str = Header(..., alias="X-User-Id")):
    """Create a new clothing item"""
    if item.user_id != user_id:
        raise HTTPException(status_code=403, detail="User ID mismatch")
    
    try:
        item_data = item.model_dump()
        created_item = supabase_service.create_item(item_data)
        return created_item
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/{item_id}", response_model=ClothingItem)
async def update_item(
    item_id: str,
    item_update: ClothingItemUpdate,
    user_id: str = Header(..., alias="X-User-Id")
):
    """Update a clothing item"""
    # Remove None values
    update_data = {k: v for k, v in item_update.model_dump().items() if v is not None}
    
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields to update")
    
    try:
        updated_item = supabase_service.update_item(item_id, user_id, update_data)
        if not updated_item:
            raise HTTPException(status_code=404, detail="Item not found")
        return updated_item
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{item_id}")
async def delete_item(item_id: str, user_id: str = Header(..., alias="X-User-Id")):
    """Delete a clothing item"""
    success = supabase_service.delete_item(item_id, user_id)
    if not success:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"message": "Item deleted successfully"}

