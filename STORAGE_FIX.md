# Fix Storage RLS Policy Error

If you're still getting the RLS policy error after adding policies, try these steps:

## Step 1: Verify the File Path Structure

The file path should be: `{user_id}/{filename}` (NOT `clothing-items/{user_id}/{filename}`)

The code has been updated to use the correct path structure.

## Step 2: Drop and Recreate Policies

Run this SQL in your Supabase SQL Editor:

```sql
-- Drop existing policies
DROP POLICY IF EXISTS "Users can upload their own files" ON storage.objects;
DROP POLICY IF EXISTS "Users can view their own files" ON storage.objects;
DROP POLICY IF EXISTS "Users can update their own files" ON storage.objects;
DROP POLICY IF EXISTS "Users can delete their own files" ON storage.objects;

-- Recreate policies with correct folder check
CREATE POLICY "Users can upload their own files"
ON storage.objects FOR INSERT
TO authenticated
WITH CHECK (
  bucket_id = 'clothing-items' AND
  (storage.foldername(name))[1] = auth.uid()::text
);

CREATE POLICY "Users can view their own files"
ON storage.objects FOR SELECT
TO authenticated
USING (
  bucket_id = 'clothing-items' AND
  (storage.foldername(name))[1] = auth.uid()::text
);

CREATE POLICY "Users can delete their own files"
ON storage.objects FOR DELETE
TO authenticated
USING (
  bucket_id = 'clothing-items' AND
  (storage.foldername(name))[1] = auth.uid()::text
);
```

## Step 3: Alternative - Make Bucket Public (Quick Test)

If you want to test quickly without RLS:

1. Go to "Storage" > "Buckets"
2. Click on `clothing-items` bucket
3. Toggle "Public bucket" to ON
4. This bypasses RLS (use only for testing)

## Step 4: Verify Authentication

Make sure the user is properly authenticated. Add this debug code temporarily:

```typescript
const { data: { session } } = await supabase.auth.getSession();
console.log('Session:', session?.user?.id);
console.log('File path:', filePath);
```

The session should have a valid user ID that matches the folder name in the file path.

## Step 5: Check Policy Execution

In Supabase Dashboard:
1. Go to "Storage" > "Policies"
2. Select `clothing-items` bucket
3. Verify the policies are active and correct
4. Check if there are any conflicting policies

