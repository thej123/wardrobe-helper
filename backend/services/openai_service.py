from openai import OpenAI
import os
from typing import List, Dict, Any
from models.schemas import ClothingItem


class OpenAIService:
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY must be set in environment variables")
        self.client = OpenAI(api_key=api_key)

    def generate_outfit_suggestions(
        self, items: List[Dict[str, Any]], num_suggestions: int = 3
    ) -> List[Dict[str, Any]]:
        """Generate outfit suggestions based on available clothing items"""
        
        items_description = "\n".join([
            f"- {item.get('name', 'Unknown')} ({item.get('category', 'Unknown')}, {item.get('color', 'Unknown color')})"
            for item in items
        ])

        prompt = f"""You are a fashion stylist. Based on the following clothing items in the user's wardrobe, suggest {num_suggestions} complete outfits.

Available items:
{items_description}

For each outfit suggestion:
1. Select 2-4 items that work well together
2. Explain why these items complement each other
3. Consider color coordination, style, and occasion appropriateness

Format your response as JSON with this structure:
{{
  "suggestions": [
    {{
      "item_names": ["item1", "item2", "item3"],
      "reasoning": "Why these items work together..."
    }}
  ]
}}

Only suggest outfits using items from the list above. Be creative but practical."""

        try:
            response = self.client.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {"role": "system", "content": "You are a helpful fashion stylist. Always respond with valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                response_format={"type": "json_object"}
            )

            import json
            result = json.loads(response.choices[0].message.content)
            
            # Map item names back to full item objects
            suggestions = []
            for suggestion in result.get("suggestions", []):
                item_names = suggestion.get("item_names", [])
                matched_items = [
                    item for item in items
                    if item.get("name") in item_names
                ]
                if matched_items:
                    suggestions.append({
                        "items": matched_items,
                        "reasoning": suggestion.get("reasoning", "")
                    })
            
            return suggestions[:num_suggestions]
        except Exception as e:
            print(f"Error generating outfit suggestions: {e}")
            # Return a fallback suggestion
            if items:
                return [{
                    "items": items[:3] if len(items) >= 3 else items,
                    "reasoning": "Here's a combination of items from your wardrobe."
                }]
            return []

    def describe_item(self, item: Dict[str, Any]) -> str:
        """Generate a detailed description of a clothing item"""
        
        item_info = f"""
Name: {item.get('name', 'Unknown')}
Category: {item.get('category', 'Unknown')}
Color: {item.get('color', 'Not specified')}
Brand: {item.get('brand', 'Not specified')}
"""

        prompt = f"""You are a fashion expert. Based on the following clothing item information, provide a detailed, stylish description that highlights its features, style, and potential uses.

Item information:
{item_info}

Provide a 2-3 sentence description that:
- Describes the item's style and appearance
- Suggests when and how to wear it
- Highlights its key features

Be concise but informative."""

        try:
            response = self.client.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {"role": "system", "content": "You are a helpful fashion expert."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=200
            )

            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"Error generating item description: {e}")
            return f"A {item.get('category', 'item')} in {item.get('color', 'various colors')}."

    def get_style_advice(self, query: str, user_items: List[Dict[str, Any]] = None) -> str:
        """Provide style advice based on user query"""
        
        items_context = ""
        if user_items:
            items_summary = f"You have {len(user_items)} items in your wardrobe, including: "
            categories = {}
            for item in user_items:
                cat = item.get('category', 'Other')
                categories[cat] = categories.get(cat, 0) + 1
            items_context = items_summary + ", ".join([f"{count} {cat}" for cat, count in categories.items()])

        prompt = f"""You are a personal fashion stylist. A user is asking for style advice.

{items_context if items_context else "The user is building their wardrobe."}

User's question: {query}

Provide helpful, practical style advice. Be encouraging and specific. Keep your response to 2-4 sentences."""

        try:
            response = self.client.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {"role": "system", "content": "You are a helpful and friendly personal fashion stylist."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.8,
                max_tokens=300
            )

            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"Error generating style advice: {e}")
            return "I'm here to help with style advice! Try asking about outfit coordination, color matching, or wardrobe essentials."


# Global instance
openai_service = OpenAIService()

