# Troubleshooting Guide

## "Failed to download remote update" Error in Expo Go

This error typically means your phone can't connect to the Metro bundler running on your computer.

### Solution 1: Ensure Same WiFi Network
1. Make sure your phone and computer are on the **same WiFi network**
2. Check your phone's WiFi settings to confirm
3. Try disconnecting and reconnecting both devices to WiFi

### Solution 2: Check Firewall Settings
Your computer's firewall might be blocking the connection:

**macOS:**
1. Go to System Settings > Network > Firewall
2. Temporarily disable firewall to test
3. Or add an exception for Node.js/Expo

**Windows:**
1. Go to Windows Defender Firewall
2. Allow Node.js through the firewall

### Solution 3: Use Tunnel Mode (Recommended)
If you're having network issues, use Expo's tunnel mode:

```bash
npm start -- --tunnel
```

This uses Expo's servers to tunnel the connection, so it works even if devices are on different networks.

### Solution 4: Verify IP Address
1. Check your computer's IP address:
   ```bash
   # macOS/Linux
   ifconfig | grep "inet " | grep -v 127.0.0.1
   
   # Or
   ipconfig getifaddr en0
   ```

2. Update `.env` file with the correct IP:
   ```
   EXPO_PUBLIC_API_URL=http://YOUR_IP_ADDRESS:8000
   ```

3. Restart Expo after changing `.env`:
   ```bash
   # Stop Expo (Ctrl+C)
   npm start
   ```

### Solution 5: Clear Expo Cache
Sometimes clearing the cache helps:

```bash
# Stop Expo first (Ctrl+C)
npx expo start -c
```

### Solution 6: Check Backend Server
Make sure your backend is running and accessible:

```bash
cd ../backend
source venv/bin/activate
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The `--host 0.0.0.0` flag makes it accessible from other devices on your network.

### Solution 7: Test Connection
Test if your phone can reach your computer:

1. On your phone's browser, try: `http://192.168.86.31:8000/health`
2. If it works, the backend is reachable
3. If not, check firewall/network settings

## Package Version Warnings

If you see package version warnings, run:
```bash
npm install
```

## Expo Cache Permission Issues

If you see permission errors with Expo cache:
```bash
bash fix-expo-permissions.sh
```

Or manually:
```bash
sudo chown -R $(whoami) ~/.expo
```

## iOS Simulator Issues

If `xcrun simctl` errors appear, they're usually harmless if you're using Expo Go on a physical device. If you need the simulator:

1. Install Xcode from the App Store
2. Open Xcode and accept the license
3. Run: `sudo xcode-select --switch /Applications/Xcode.app/Contents/Developer`
