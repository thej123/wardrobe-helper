from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class ClothingItemBase(BaseModel):
    name: str
    category: str
    color: Optional[str] = None
    brand: Optional[str] = None
    image_url: str
    description: Optional[str] = None


class ClothingItemCreate(ClothingItemBase):
    user_id: str


class ClothingItemUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    color: Optional[str] = None
    brand: Optional[str] = None
    description: Optional[str] = None


class ClothingItem(ClothingItemBase):
    id: str
    user_id: str
    created_at: datetime

    class Config:
        from_attributes = True


class OutfitBase(BaseModel):
    name: str
    item_ids: List[str]
    image_url: Optional[str] = None


class OutfitCreate(OutfitBase):
    user_id: str


class Outfit(OutfitBase):
    id: str
    user_id: str
    created_at: datetime

    class Config:
        from_attributes = True


class OutfitSuggestionRequest(BaseModel):
    item_ids: Optional[List[str]] = None


class OutfitSuggestion(BaseModel):
    items: List[ClothingItem]
    reasoning: str


class DescribeItemRequest(BaseModel):
    item_id: str


class DescribeItemResponse(BaseModel):
    description: str


class StyleAdviceRequest(BaseModel):
    query: str


class StyleAdviceResponse(BaseModel):
    advice: str

