#!/bin/bash
# Fix Expo permissions issue
# Run this script with: bash fix-expo-permissions.sh

echo "Fixing Expo cache permissions..."
echo "You may be prompted for your password."

# Fix ownership of ~/.expo directory
sudo chown -R $(whoami) ~/.expo

# Create cache directory with proper permissions
sudo mkdir -p ~/.expo/native-modules-cache
sudo chown -R $(whoami) ~/.expo/native-modules-cache
sudo chmod 755 ~/.expo/native-modules-cache

echo "Permissions fixed! You can now run 'npm start'"

