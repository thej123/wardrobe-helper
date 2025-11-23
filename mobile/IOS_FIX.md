# Fix "No useable data found" Error on iOS

This error usually means the JavaScript bundle failed to load or there's a runtime error.

## Quick Fixes

### 1. Clear Cache and Restart
```bash
cd mobile
rm -rf .expo node_modules/.cache
npx expo start -c
```

### 2. Check Environment Variables
Make sure your `.env` file exists and has the correct values:
```bash
cat .env
```

Should show:
```
EXPO_PUBLIC_SUPABASE_URL=https://your-project.supabase.co
EXPO_PUBLIC_SUPABASE_ANON_KEY=your-anon-key
EXPO_PUBLIC_API_URL=http://192.168.86.31:8000
```

### 3. Use Tunnel Mode (Recommended for iOS)
iOS sometimes has network connectivity issues. Use tunnel mode:
```bash
npm start -- --tunnel
```

This uses Expo's servers to tunnel the connection, which is more reliable on iOS.

### 4. Check Metro Bundler Logs
Look at the terminal where Expo is running. Check for:
- Red error messages
- JavaScript syntax errors
- Missing module errors

### 5. Verify Supabase Credentials
Make sure your Supabase URL and key are correct:
1. Go to Supabase Dashboard > Settings > API
2. Copy the Project URL and anon/public key
3. Update your `.env` file
4. Restart Expo

### 6. Check for JavaScript Errors
Add error boundary to catch runtime errors. The code has been updated to handle missing environment variables gracefully.

### 7. Reinstall Dependencies
If nothing works, try a clean reinstall:
```bash
cd mobile
rm -rf node_modules package-lock.json
npm install
npx expo start -c
```

### 8. Check iOS Expo Go Version
Make sure your Expo Go app is up to date:
1. Go to App Store
2. Update Expo Go to the latest version
3. Make sure it supports SDK 54

### 9. Try Development Build
If Expo Go continues to have issues, consider creating a development build:
```bash
npx expo prebuild
npx expo run:ios
```

## Common Causes

1. **Missing Environment Variables** - Supabase URL/key not set
2. **Network Issues** - Phone can't reach Metro bundler
3. **Cache Issues** - Old cached code causing conflicts
4. **Version Mismatch** - Expo Go version doesn't match SDK 54
5. **JavaScript Errors** - Runtime error preventing app from loading

## Debug Steps

1. Check Metro bundler terminal for errors
2. Check iOS device logs (if using Xcode)
3. Try on Android to see if it's iOS-specific
4. Check network connectivity between devices
5. Verify all environment variables are set

