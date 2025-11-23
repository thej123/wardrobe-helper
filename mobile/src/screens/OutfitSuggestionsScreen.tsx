import React, { useEffect, useState } from 'react';
import {
  View,
  Text,
  StyleSheet,
  ScrollView,
  TouchableOpacity,
  ActivityIndicator,
  Alert,
  Image,
} from 'react-native';
import { apiService, OutfitSuggestion } from '../services/api';

export default function OutfitSuggestionsScreen() {
  const [suggestions, setSuggestions] = useState<OutfitSuggestion[]>([]);
  const [loading, setLoading] = useState(false);

  const getSuggestions = async () => {
    try {
      setLoading(true);
      const data = await apiService.getOutfitSuggestions();
      setSuggestions(data);
    } catch (error: any) {
      Alert.alert('Error', error.message || 'Failed to get outfit suggestions');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    getSuggestions();
  }, []);

  return (
    <ScrollView style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.title}>Outfit Suggestions</Text>
        <Text style={styles.subtitle}>AI-powered outfit recommendations</Text>
      </View>

      {loading ? (
        <View style={styles.centerContainer}>
          <ActivityIndicator size="large" />
          <Text style={styles.loadingText}>Generating suggestions...</Text>
        </View>
      ) : suggestions.length === 0 ? (
        <View style={styles.centerContainer}>
          <Text style={styles.emptyText}>No suggestions available</Text>
          <Text style={styles.emptySubtext}>Add items to your wardrobe first</Text>
        </View>
      ) : (
        <View style={styles.suggestionsContainer}>
          {suggestions.map((suggestion, index) => (
            <View key={index} style={styles.suggestionCard}>
              <Text style={styles.suggestionTitle}>Outfit {index + 1}</Text>
              
              <View style={styles.itemsContainer}>
                {suggestion.items.map((item, itemIndex) => (
                  <View key={itemIndex} style={styles.itemPreview}>
                    {item.image_url ? (
                      <Image source={{ uri: item.image_url }} style={styles.itemPreviewImage} />
                    ) : (
                      <View style={styles.itemPreviewPlaceholder}>
                        <Text style={styles.itemPreviewText}>{item.name}</Text>
                      </View>
                    )}
                    <Text style={styles.itemPreviewName} numberOfLines={1}>
                      {item.name}
                    </Text>
                  </View>
                ))}
              </View>

              <View style={styles.reasoningContainer}>
                <Text style={styles.reasoningTitle}>Why this works:</Text>
                <Text style={styles.reasoningText}>{suggestion.reasoning}</Text>
              </View>
            </View>
          ))}
        </View>
      )}

      <TouchableOpacity
        style={styles.refreshButton}
        onPress={getSuggestions}
        disabled={loading}
      >
        <Text style={styles.refreshButtonText}>Get New Suggestions</Text>
      </TouchableOpacity>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#fff',
  },
  header: {
    padding: 20,
    paddingBottom: 12,
  },
  title: {
    fontSize: 28,
    fontWeight: 'bold',
    marginBottom: 4,
  },
  subtitle: {
    fontSize: 14,
    color: '#666',
  },
  centerContainer: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    padding: 40,
    minHeight: 300,
  },
  loadingText: {
    marginTop: 12,
    color: '#666',
  },
  emptyText: {
    fontSize: 18,
    fontWeight: '600',
    marginBottom: 8,
    textAlign: 'center',
  },
  emptySubtext: {
    fontSize: 14,
    color: '#666',
    textAlign: 'center',
  },
  suggestionsContainer: {
    padding: 20,
    gap: 20,
  },
  suggestionCard: {
    backgroundColor: '#f9f9f9',
    borderRadius: 12,
    padding: 16,
    borderWidth: 1,
    borderColor: '#e0e0e0',
  },
  suggestionTitle: {
    fontSize: 18,
    fontWeight: 'bold',
    marginBottom: 12,
  },
  itemsContainer: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    gap: 12,
    marginBottom: 16,
  },
  itemPreview: {
    width: 80,
    alignItems: 'center',
  },
  itemPreviewImage: {
    width: 80,
    height: 80,
    borderRadius: 8,
    marginBottom: 4,
  },
  itemPreviewPlaceholder: {
    width: 80,
    height: 80,
    backgroundColor: '#ddd',
    borderRadius: 8,
    justifyContent: 'center',
    alignItems: 'center',
    marginBottom: 4,
  },
  itemPreviewText: {
    fontSize: 10,
    textAlign: 'center',
    padding: 4,
  },
  itemPreviewName: {
    fontSize: 12,
    textAlign: 'center',
  },
  reasoningContainer: {
    backgroundColor: '#fff',
    borderRadius: 8,
    padding: 12,
  },
  reasoningTitle: {
    fontSize: 14,
    fontWeight: '600',
    marginBottom: 8,
  },
  reasoningText: {
    fontSize: 14,
    lineHeight: 20,
    color: '#333',
  },
  refreshButton: {
    margin: 20,
    marginTop: 8,
    backgroundColor: '#007AFF',
    borderRadius: 8,
    padding: 16,
    alignItems: 'center',
  },
  refreshButtonText: {
    color: '#fff',
    fontSize: 16,
    fontWeight: '600',
  },
});

