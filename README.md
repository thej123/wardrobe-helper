# Wardrobe Helper

A mobile app prototype for managing your wardrobe with AI-powered outfit suggestions, built with React Native + Expo, FastAPI, Supabase, and OpenAI.

## Features

- 📱 Cross-platform mobile app (iOS & Android)
- 🔐 User authentication with Supabase
- 📸 Image upload for clothing items
- 🗄️ Cloud storage for images and videos
- 🤖 AI-powered outfit suggestions using ChatGPT
- 📝 AI-generated clothing descriptions
- 💡 Style advice from AI
- 👔 Wardrobe management (add, view, edit, delete items)
- 🎨 Outfit creation and management

## Project Structure

```
wardrobe_helper/
├── mobile/              # React Native + Expo app
│   ├── src/
│   │   ├── screens/     # App screens
│   │   ├── services/    # API and Supabase clients
│   │   ├── navigation/  # Navigation setup
│   │   └── components/  # Reusable components
│   └── package.json
├── backend/             # FastAPI Python server
│   ├── routers/         # API route handlers
│   ├── services/        # Business logic (OpenAI, Supabase)
│   ├── models/          # Pydantic models
│   └── main.py          # FastAPI app entry
├── backend/supabase/    # Database migrations
│   └── migrations/      # SQL migration files
└── pics/                # Existing images (to be migrated)
```

## Prerequisites

- Node.js 18+ and npm/yarn
- Python 3.9+
- Supabase account (free tier works)
- OpenAI API key
- Expo CLI (optional, for development)

## Setup Instructions

### 1. Supabase Setup

Follow the instructions in `backend/supabase/README.md` to:
- Create a Supabase project
- Run database migrations
- Configure storage bucket
- Get your API credentials

### 2. Backend Setup

```bash
cd backend

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env and add your credentials:
# - SUPABASE_URL
# - SUPABASE_ANON_KEY
# - SUPABASE_SERVICE_ROLE_KEY
# - OPENAI_API_KEY

# Run the server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`
API documentation: `http://localhost:8000/docs`

### 3. Mobile App Setup

```bash
cd mobile

# Install dependencies
npm install

# Create .env file
cp .env.example .env
# Edit .env and add:
# - EXPO_PUBLIC_SUPABASE_URL
# - EXPO_PUBLIC_SUPABASE_ANON_KEY
# - EXPO_PUBLIC_API_URL (http://localhost:8000 for local dev)

# Start Expo development server
npm start
```

Then:
- Press `i` for iOS simulator
- Press `a` for Android emulator
- Scan QR code with Expo Go app on your phone

## Environment Variables

### Backend (.env)
```
SUPABASE_URL=your_supabase_project_url
SUPABASE_ANON_KEY=your_supabase_anon_key
SUPABASE_SERVICE_ROLE_KEY=your_supabase_service_role_key
OPENAI_API_KEY=your_openai_api_key
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8081
```

### Mobile (.env)
```
EXPO_PUBLIC_SUPABASE_URL=your_supabase_project_url
EXPO_PUBLIC_SUPABASE_ANON_KEY=your_supabase_anon_key
EXPO_PUBLIC_API_URL=http://localhost:8000
```

**Note:** For mobile app on physical device, replace `localhost` with your computer's local IP address (e.g., `http://192.168.1.100:8000`)

## API Endpoints

### Authentication
- `GET /api/auth/profile` - Get user profile

### Items
- `GET /api/items` - Get all clothing items
- `GET /api/items/{id}` - Get specific item
- `POST /api/items` - Create new item
- `PUT /api/items/{id}` - Update item
- `DELETE /api/items/{id}` - Delete item

### Outfits
- `GET /api/outfits` - Get all outfits
- `POST /api/outfits` - Create new outfit
- `DELETE /api/outfits/{id}` - Delete outfit

### AI Features
- `POST /api/ai/outfit-suggestions` - Get AI outfit suggestions
- `POST /api/ai/describe-item` - Generate item description
- `POST /api/ai/style-advice` - Get style advice

All endpoints require `X-User-Id` header (automatically added by mobile app).

## Development

### Running Backend
```bash
cd backend
uvicorn main:app --reload
```

### Running Mobile App
```bash
cd mobile
npm start
```

### Running Mobile App when caches issues
```bash
cd mobile
npx expo start -c
```

### Database Migrations
Add new migrations in `backend/supabase/migrations/` and run them in Supabase SQL Editor.

#### For local prototype running
PRE-STEP: Create .env folder in backend and mobile folder. Add the API keys to it

1. Need to run the backend server in a laptop that is connected to the common wifi in the home
2. Run the below command from the backend folder
```
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
3. Run the below command from the mobile folder
```
npm start -- --tunnel
```
4. Scan the QR code that appears in the terminal

PS: Once the QR is scanned and compiled on your phone, you can stop the npm. Only need the backend server running.


## Tech Stack

- **Mobile:** React Native, Expo, TypeScript, React Navigation
- **Backend:** FastAPI, Python, Pydantic
- **Database:** Supabase (PostgreSQL)
- **Storage:** Supabase Storage
- **AI:** OpenAI GPT-4
- **Authentication:** Supabase Auth

## Next Steps

- [ ] Migrate existing images from `pics/` to Supabase Storage
- [ ] Add image editing/cropping features
- [ ] Implement outfit saving functionality
- [ ] Add search and filtering
- [ ] Add user preferences and settings
- [ ] Implement push notifications
- [ ] Add social features (share outfits)
- [ ] Improve AI suggestions with more context

## License

MIT

