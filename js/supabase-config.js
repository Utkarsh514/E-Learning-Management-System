/**
 * Supabase Configuration
 * Initializes the Supabase client for the EduLearners app
 */
const SUPABASE_URL = 'https://jbevbgujyrqnufschucz.supabase.co';
const SUPABASE_ANON_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImpiZXZiZ3VqeXJxbnVmc2NodWN6Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODA5Njg2MDQsImV4cCI6MjA5NjU0NDYwNH0.UtYZho1nxbevJnBxC-wd4u7bex4u6SIks5HmcLVcHcI';

// Initialize the Supabase client (use 'sb' to avoid conflict with the CDN's global 'supabase')
const sb = window.supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY);
