# Quick Start Guide

Get your Wardrobe Helper app running in 5 steps!

## Step 1: Set Up Supabase (5 minutes)

1. Go to [supabase.com](https://supabase.com) and create a free account
2. Create a new project named "wardrobe-helper"
3. Wait for project to initialize
4. Go to **SQL Editor** and run the migration from `backend/supabase/migrations/001_initial_schema.sql`
5. Go to **Storage** and create a bucket named `clothing-items` (make it public)
6. Go to **Settings > API** and copy:
   - Project URL
   - `anon` public key
   - `service_role` key (keep secret!)

## Step 2: Get OpenAI API Key (2 minutes)

1. Go to [platform.openai.com](https://platform.openai.com)
2. Sign up or log in
3. Go to **API Keys** section
4. Create a new secret key
5. Copy the key (you won't see it again!)

## Step 3: Set Up Backend (3 minutes)

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cat > .env << EOF
SUPABASE_URL=your_supabase_url_here
SUPABASE_ANON_KEY=your_anon_key_here
SUPABASE_SERVICE_ROLE_KEY=your_service_role_key_here
OPENAI_API_KEY=your_openai_key_here
ALLOWED_ORIGINS=http://localhost:8081
EOF

# Edit .env and paste your actual keys

# Start server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend should now be running at `http://localhost:8000`

## Step 4: Set Up Mobile App (3 minutes)

```bash
cd mobile

# Install dependencies
npm install

# Create .env file
cat > .env << EOF
EXPO_PUBLIC_SUPABASE_URL=your_supabase_url_here
EXPO_PUBLIC_SUPABASE_ANON_KEY=your_anon_key_here
EXPO_PUBLIC_API_URL=http://localhost:8000
EOF

# Edit .env and paste your actual keys

# Start Expo
npm start
```

**Important:** If testing on a physical device:
- Find your computer's local IP: `ipconfig` (Windows) or `ifconfig` (Mac/Linux)
- Update `EXPO_PUBLIC_API_URL` in mobile `.env` to use your IP: `http://192.168.1.XXX:8000`

## Step 5: Run the App

1. Make sure backend is running (Step 3)
2. Make sure mobile app is running (Step 4)
3. Press `i` for iOS simulator or `a` for Android emulator
4. Or scan QR code with Expo Go app on your phone

## First Time Using the App

1. **Sign Up**: Create a new account with your email
2. **Verify Email**: Check your email and click the verification link (if required by Supabase)
3. **Add Your First Item**: 
   - Tap "Add Item"
   - Take a photo or choose from gallery
   - Fill in name and category
   - Tap "Add to Wardrobe"
4. **Get Suggestions**: Tap "Suggestions" to see AI-powered outfit recommendations!

## Troubleshooting

### Backend won't start
- Check that all environment variables are set in `backend/.env`
- Make sure port 8000 is not in use
- Verify Python version is 3.9+

### Mobile app can't connect to backend
- Make sure backend is running
- Check `EXPO_PUBLIC_API_URL` in mobile `.env`
- For physical device, use your computer's IP address instead of `localhost`
- Make sure phone and computer are on the same network

### Images won't upload
- Verify Supabase storage bucket `clothing-items` exists and is public
- Check Supabase credentials in both backend and mobile `.env` files

### AI features not working
- Verify `OPENAI_API_KEY` is set in `backend/.env`
- Check that you have OpenAI API credits
- Check backend logs for error messages

## Need Help?

- Check the main [README.md](README.md) for detailed documentation
- Review Supabase setup in `backend/supabase/README.md`
- Check API docs at `http://localhost:8000/docs` when backend is running

