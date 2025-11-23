from fastapi import APIRouter, HTTPException, Header
from typing import List
from models.schemas import Outfit, OutfitCreate
from services.supabase_service import supabase_service

router = APIRouter()


@router.get("/", response_model=List[Outfit])
async def get_outfits(user_id: str = Header(..., alias="X-User-Id")):
    """Get all outfits for the authenticated user"""
    try:
        outfits = supabase_service.get_user_outfits(user_id)
        return outfits
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/", response_model=Outfit)
async def create_outfit(outfit: OutfitCreate, user_id: str = Header(..., alias="X-User-Id")):
    """Create a new outfit"""
    if outfit.user_id != user_id:
        raise HTTPException(status_code=403, detail="User ID mismatch")
    
    try:
        outfit_data = outfit.model_dump()
        created_outfit = supabase_service.create_outfit(outfit_data)
        return created_outfit
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{outfit_id}")
async def delete_outfit(outfit_id: str, user_id: str = Header(..., alias="X-User-Id")):
    """Delete an outfit"""
    success = supabase_service.delete_outfit(outfit_id, user_id)
    if not success:
        raise HTTPException(status_code=404, detail="Outfit not found")
    return {"message": "Outfit deleted successfully"}

