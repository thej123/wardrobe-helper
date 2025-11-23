# Quick Fix: Storage RLS Policy Error

If you're getting this error:
```
[StorageApiError: new row violates row-level security policy]
```

## Quick Solution

1. **Go to your Supabase Dashboard**
   - Navigate to: https://supabase.com/dashboard
   - Select your project

2. **Open SQL Editor**
   - Click "SQL Editor" in the left sidebar
   - Click "New Query"

3. **Run this SQL:**
   ```sql
   -- Allow authenticated users to upload files to their own folder
   CREATE POLICY "Users can upload their own files"
   ON storage.objects FOR INSERT
   TO authenticated
   WITH CHECK (
     bucket_id = 'clothing-items' AND
     (storage.foldername(name))[1] = auth.uid()::text
   );

   -- Allow authenticated users to view their own files
   CREATE POLICY "Users can view their own files"
   ON storage.objects FOR SELECT
   TO authenticated
   USING (
     bucket_id = 'clothing-items' AND
     (storage.foldername(name))[1] = auth.uid()::text
   );

   -- Allow authenticated users to delete their own files
   CREATE POLICY "Users can delete their own files"
   ON storage.objects FOR DELETE
   TO authenticated
   USING (
     bucket_id = 'clothing-items' AND
     (storage.foldername(name))[1] = auth.uid()::text
   );
   ```

4. **Click "Run"** to execute the SQL

5. **Try uploading again** - the error should be resolved!

## Alternative: Make Bucket Public (Less Secure)

If you want to skip RLS policies (not recommended for production):

1. Go to "Storage" > "Buckets"
2. Click on `clothing-items` bucket
3. Toggle "Public bucket" to ON
4. This allows anyone to upload/view files (use only for testing)

## Verify It's Working

After setting up the policies, try uploading an image again. The file should upload successfully and you should see it in:
- Supabase Dashboard > Storage > clothing-items > {your-user-id}/

