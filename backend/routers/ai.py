from fastapi import APIRouter, HTTPException, Header
from typing import List
from models.schemas import (
    OutfitSuggestionRequest,
    OutfitSuggestion,
    DescribeItemRequest,
    DescribeItemResponse,
    StyleAdviceRequest,
    StyleAdviceResponse,
)
from services.supabase_service import supabase_service
from services.openai_service import openai_service

router = APIRouter()


@router.post("/outfit-suggestions", response_model=List[OutfitSuggestion])
async def get_outfit_suggestions(
    request: OutfitSuggestionRequest,
    user_id: str = Header(..., alias="X-User-Id")
):
    """Get AI-generated outfit suggestions"""
    try:
        # Get all user items or specific items if item_ids provided
        if request.item_ids:
            items = supabase_service.get_items_by_ids(request.item_ids, user_id)
        else:
            items = supabase_service.get_user_items(user_id)
        
        if not items:
            raise HTTPException(status_code=404, detail="No items found in wardrobe")
        
        suggestions = openai_service.generate_outfit_suggestions(items, num_suggestions=3)
        return suggestions
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/describe-item", response_model=DescribeItemResponse)
async def describe_item(
    request: DescribeItemRequest,
    user_id: str = Header(..., alias="X-User-Id")
):
    """Generate AI description for a clothing item"""
    try:
        item = supabase_service.get_item(request.item_id, user_id)
        if not item:
            raise HTTPException(status_code=404, detail="Item not found")
        
        description = openai_service.describe_item(item)
        return DescribeItemResponse(description=description)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/style-advice", response_model=StyleAdviceResponse)
async def get_style_advice(
    request: StyleAdviceRequest,
    user_id: str = Header(..., alias="X-User-Id")
):
    """Get AI-powered style advice"""
    try:
        user_items = supabase_service.get_user_items(user_id)
        advice = openai_service.get_style_advice(request.query, user_items)
        return StyleAdviceResponse(advice=advice)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

