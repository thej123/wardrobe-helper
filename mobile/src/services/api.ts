import axios from 'axios';
import Constants from 'expo-constants';
import { supabase } from './supabase';

const API_BASE_URL = Constants.expoConfig?.extra?.apiUrl || process.env.EXPO_PUBLIC_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: `${API_BASE_URL}/api`,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add auth token interceptor
api.interceptors.request.use(async (config) => {
  // Get user ID from Supabase session
  const { data: { session } } = await supabase.auth.getSession();
  if (session?.user) {
    config.headers['X-User-Id'] = session.user.id;
  }
  return config;
});

export interface ClothingItem {
  id?: string;
  user_id: string;
  name: string;
  category: string;
  color?: string;
  brand?: string;
  image_url: string;
  description?: string;
  created_at?: string;
}

export interface Outfit {
  id?: string;
  user_id: string;
  name: string;
  item_ids: string[];
  image_url?: string;
  created_at?: string;
}

export interface OutfitSuggestion {
  items: ClothingItem[];
  reasoning: string;
}

export const apiService = {
  // Items
  getItems: async (): Promise<ClothingItem[]> => {
    const response = await api.get('/items');
    return response.data;
  },

  getItem: async (id: string): Promise<ClothingItem> => {
    const response = await api.get(`/items/${id}`);
    return response.data;
  },

  createItem: async (item: Omit<ClothingItem, 'id' | 'created_at'>): Promise<ClothingItem> => {
    const response = await api.post('/items', item);
    return response.data;
  },

  updateItem: async (id: string, item: Partial<ClothingItem>): Promise<ClothingItem> => {
    const response = await api.put(`/items/${id}`, item);
    return response.data;
  },

  deleteItem: async (id: string): Promise<void> => {
    await api.delete(`/items/${id}`);
  },

  // Outfits
  getOutfits: async (): Promise<Outfit[]> => {
    const response = await api.get('/outfits');
    return response.data;
  },

  createOutfit: async (outfit: Omit<Outfit, 'id' | 'created_at'>): Promise<Outfit> => {
    const response = await api.post('/outfits', outfit);
    return response.data;
  },

  deleteOutfit: async (id: string): Promise<void> => {
    await api.delete(`/outfits/${id}`);
  },

  // AI Features
  getOutfitSuggestions: async (itemIds?: string[]): Promise<OutfitSuggestion[]> => {
    const response = await api.post('/ai/outfit-suggestions', { item_ids: itemIds });
    return response.data;
  },

  describeItem: async (itemId: string): Promise<{ description: string }> => {
    const response = await api.post(`/ai/describe-item`, { item_id: itemId });
    return response.data;
  },

  getStyleAdvice: async (query: string): Promise<{ advice: string }> => {
    const response = await api.post('/ai/style-advice', { query });
    return response.data;
  },
};

export default api;

