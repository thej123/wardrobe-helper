import React, { useEffect, useState } from 'react';
import {
  View,
  Text,
  StyleSheet,
  Image,
  ScrollView,
  TouchableOpacity,
  ActivityIndicator,
  Alert,
} from 'react-native';
import { apiService } from '../services/api';
import { ClothingItem } from '../services/api';

export default function ItemDetailScreen({ route }: any) {
  const { item: initialItem } = route.params;
  const [item, setItem] = useState<ClothingItem>(initialItem);
  const [loading, setLoading] = useState(false);
  const [description, setDescription] = useState<string | null>(null);
  const [loadingDescription, setLoadingDescription] = useState(false);

  const loadDescription = async () => {
    if (!item.id) return;
    
    try {
      setLoadingDescription(true);
      const result = await apiService.describeItem(item.id);
      setDescription(result.description);
    } catch (error) {
      Alert.alert('Error', 'Failed to generate description');
    } finally {
      setLoadingDescription(false);
    }
  };

  return (
    <ScrollView style={styles.container}>
      {item.image_url && (
        <Image source={{ uri: item.image_url }} style={styles.image} />
      )}
      
      <View style={styles.content}>
        <Text style={styles.name}>{item.name}</Text>
        <Text style={styles.category}>{item.category}</Text>
        
        {item.color && (
          <View style={styles.infoRow}>
            <Text style={styles.label}>Color:</Text>
            <Text style={styles.value}>{item.color}</Text>
          </View>
        )}
        
        {item.brand && (
          <View style={styles.infoRow}>
            <Text style={styles.label}>Brand:</Text>
            <Text style={styles.value}>{item.brand}</Text>
          </View>
        )}

        <TouchableOpacity
          style={styles.descriptionButton}
          onPress={loadDescription}
          disabled={loadingDescription}
        >
          {loadingDescription ? (
            <ActivityIndicator color="#007AFF" />
          ) : (
            <Text style={styles.descriptionButtonText}>
              {description ? 'Regenerate Description' : 'Generate AI Description'}
            </Text>
          )}
        </TouchableOpacity>

        {description && (
          <View style={styles.descriptionContainer}>
            <Text style={styles.descriptionTitle}>AI Description:</Text>
            <Text style={styles.descriptionText}>{description}</Text>
          </View>
        )}
      </View>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#fff',
  },
  image: {
    width: '100%',
    height: 400,
    resizeMode: 'cover',
  },
  content: {
    padding: 20,
  },
  name: {
    fontSize: 24,
    fontWeight: 'bold',
    marginBottom: 4,
  },
  category: {
    fontSize: 16,
    color: '#666',
    marginBottom: 16,
  },
  infoRow: {
    flexDirection: 'row',
    marginBottom: 12,
  },
  label: {
    fontSize: 16,
    fontWeight: '600',
    marginRight: 8,
  },
  value: {
    fontSize: 16,
    color: '#333',
  },
  descriptionButton: {
    marginTop: 16,
    padding: 12,
    borderWidth: 1,
    borderColor: '#007AFF',
    borderRadius: 8,
    alignItems: 'center',
  },
  descriptionButtonText: {
    color: '#007AFF',
    fontSize: 16,
    fontWeight: '600',
  },
  descriptionContainer: {
    marginTop: 16,
    padding: 16,
    backgroundColor: '#f5f5f5',
    borderRadius: 8,
  },
  descriptionTitle: {
    fontSize: 16,
    fontWeight: '600',
    marginBottom: 8,
  },
  descriptionText: {
    fontSize: 14,
    lineHeight: 20,
    color: '#333',
  },
});

