# Supabase Setup Instructions

## 1. Create Supabase Project

1. Go to [https://supabase.com](https://supabase.com)
2. Sign up or log in
3. Click "New Project"
4. Fill in:
   - Project name: `wardrobe-helper`
   - Database password: (choose a strong password)
   - Region: (choose closest to you)
5. Wait for the project to be created (takes a few minutes)

## 2. Run Database Migrations

1. Go to your Supabase project dashboard
2. Navigate to "SQL Editor"
3. Copy and paste the contents of `migrations/001_initial_schema.sql`
4. Click "Run" to execute the migration

Alternatively, you can use the Supabase CLI:
```bash
supabase db push
```

## 3. Configure Storage Bucket

1. Go to "Storage" in your Supabase dashboard
2. Click "Create a new bucket"
3. Name: `clothing-items`
4. Make it **Public** (or configure RLS policies for private access)
5. Click "Create bucket"

### Storage Policies (REQUIRED)

**Important:** You MUST set up storage policies for the bucket to work. Even if the bucket is public, RLS policies are still needed for authenticated uploads.

**Option 1: Run the migration (Recommended)**
1. Go to your Supabase project dashboard
2. Navigate to "SQL Editor"
3. Copy and paste the contents of `migrations/002_storage_policies.sql`
4. Click "Run" to execute

**Option 2: Manual setup via Dashboard**
1. Go to "Storage" > "Policies" in your Supabase dashboard
2. Select the `clothing-items` bucket
3. Click "New Policy"
4. Create these policies (see `migrations/002_storage_policies.sql` for the SQL)

**What the policies do:**
- Allow authenticated users to upload files to folders named with their user ID
- Allow users to view only their own files
- Allow users to update/delete only their own files

**Note:** The file path structure is `clothing-items/{user_id}/{filename}`, so users can only access files in their own folder.

## 4. Get Your Credentials

1. Go to "Settings" > "API"
2. Copy the following:
   - **Project URL** (for `SUPABASE_URL`)
   - **anon/public key** (for `SUPABASE_ANON_KEY`)
   - **service_role key** (for `SUPABASE_SERVICE_ROLE_KEY` - keep this secret!)

## 5. Update Environment Variables

Add these to your `.env` files:

**Backend `.env`:**
```
SUPABASE_URL=your_project_url
SUPABASE_ANON_KEY=your_anon_key
SUPABASE_SERVICE_ROLE_KEY=your_service_role_key
```

**Mobile `.env`:**
```
EXPO_PUBLIC_SUPABASE_URL=your_project_url
EXPO_PUBLIC_SUPABASE_ANON_KEY=your_anon_key
EXPO_PUBLIC_API_URL=http://localhost:8000
```

## 6. Test the Setup

1. Try creating a user account in the mobile app
2. Verify the user appears in Supabase "Authentication" > "Users"
3. Try uploading an image and verify it appears in "Storage" > "clothing-items"

