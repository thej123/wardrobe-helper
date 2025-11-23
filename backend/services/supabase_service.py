from supabase import create_client, Client
import os
from typing import Optional, List, Dict, Any
from models.schemas import ClothingItem, Outfit


class SupabaseService:
    def __init__(self):
        supabase_url = os.getenv("SUPABASE_URL")
        supabase_key = os.getenv("SUPABASE_SERVICE_ROLE_KEY") or os.getenv("SUPABASE_ANON_KEY")
        
        if not supabase_url or not supabase_key:
            missing = []
            if not supabase_url:
                missing.append("SUPABASE_URL")
            if not supabase_key:
                missing.append("SUPABASE_SERVICE_ROLE_KEY or SUPABASE_ANON_KEY")
            raise ValueError(
                f"Missing environment variables: {', '.join(missing)}. "
                "Please check your .env file in the backend directory."
            )
        
        self.client: Client = create_client(supabase_url, supabase_key)

    def get_user_items(self, user_id: str) -> List[Dict[str, Any]]:
        """Get all clothing items for a user"""
        response = self.client.table("clothing_items").select("*").eq("user_id", user_id).execute()
        return response.data

    def get_item(self, item_id: str, user_id: str) -> Optional[Dict[str, Any]]:
        """Get a specific clothing item"""
        response = (
            self.client.table("clothing_items")
            .select("*")
            .eq("id", item_id)
            .eq("user_id", user_id)
            .execute()
        )
        return response.data[0] if response.data else None

    def create_item(self, item_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new clothing item"""
        response = self.client.table("clothing_items").insert(item_data).execute()
        return response.data[0] if response.data else None

    def update_item(self, item_id: str, user_id: str, item_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Update a clothing item"""
        response = (
            self.client.table("clothing_items")
            .update(item_data)
            .eq("id", item_id)
            .eq("user_id", user_id)
            .execute()
        )
        return response.data[0] if response.data else None

    def delete_item(self, item_id: str, user_id: str) -> bool:
        """Delete a clothing item"""
        response = (
            self.client.table("clothing_items")
            .delete()
            .eq("id", item_id)
            .eq("user_id", user_id)
            .execute()
        )
        return len(response.data) > 0

    def get_user_outfits(self, user_id: str) -> List[Dict[str, Any]]:
        """Get all outfits for a user"""
        response = self.client.table("outfits").select("*").eq("user_id", user_id).execute()
        return response.data

    def create_outfit(self, outfit_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new outfit"""
        response = self.client.table("outfits").insert(outfit_data).execute()
        return response.data[0] if response.data else None

    def delete_outfit(self, outfit_id: str, user_id: str) -> bool:
        """Delete an outfit"""
        response = (
            self.client.table("outfits")
            .delete()
            .eq("id", outfit_id)
            .eq("user_id", user_id)
            .execute()
        )
        return len(response.data) > 0

    def get_items_by_ids(self, item_ids: List[str], user_id: str) -> List[Dict[str, Any]]:
        """Get multiple items by their IDs"""
        if not item_ids:
            return []
        response = (
            self.client.table("clothing_items")
            .select("*")
            .in_("id", item_ids)
            .eq("user_id", user_id)
            .execute()
        )
        return response.data


# Global instance
supabase_service = SupabaseService()

