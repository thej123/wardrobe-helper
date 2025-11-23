import React from 'react';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';
import { createNativeStackNavigator } from '@react-navigation/native-stack';
import HomeScreen from '../screens/HomeScreen';
import WardrobeScreen from '../screens/WardrobeScreen';
import AddItemScreen from '../screens/AddItemScreen';
import OutfitSuggestionsScreen from '../screens/OutfitSuggestionsScreen';
import ItemDetailScreen from '../screens/ItemDetailScreen';

const Tab = createBottomTabNavigator();
const Stack = createNativeStackNavigator();

function WardrobeStack() {
  return (
    <Stack.Navigator>
      <Stack.Screen name="WardrobeList" component={WardrobeScreen} options={{ title: 'My Wardrobe' }} />
      <Stack.Screen name="ItemDetail" component={ItemDetailScreen} options={{ title: 'Item Details' }} />
    </Stack.Navigator>
  );
}

export default function MainNavigator() {
  return (
    <Tab.Navigator>
      <Tab.Screen name="Home" component={HomeScreen} />
      <Tab.Screen name="Wardrobe" component={WardrobeStack} />
      <Tab.Screen name="Add Item" component={AddItemScreen} />
      <Tab.Screen name="Suggestions" component={OutfitSuggestionsScreen} />
    </Tab.Navigator>
  );
}

