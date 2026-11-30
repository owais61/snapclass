# SnapClass – AI Attendance System

Face and voice recognition based attendance app for classrooms.
Teachers take attendance from a class photo or a voice recording; students log in with FaceID and join classes via QR code.

**Live demo:** <ADD-YOUR-STREAMLIT-LINK>

## Features
- Student FaceID login and self-registration (face + optional voice profile)
- Teacher dashboard: create subjects, share QR/link for enrollment, view attendance records
- AI attendance from one or more class photos (dlib 128-d face embeddings + SVM classifier)
- Voice attendance using speaker embeddings (Resemblyzer)
- Password hashing with bcrypt, Supabase (PostgreSQL) backend with Row Level Security

## Tech stack
Python, Streamlit, Supabase, dlib, scikit-learn, Resemblyzer, librosa, NumPy, pandas

## Run locally
```bash
pip install -r requirements.txt
mkdir .streamlit
# create .streamlit/secrets.toml with:
# SUPABASE_URL = "https://xxxx.supabase.co"
# SUPABASE_KEY = "your-secret-key"
# APP_URL = "http://localhost:8501"
streamlit run app.py
```
Create the tables using `schema.sql` in the Supabase SQL Editor first.

## Credits
Built following a course project by Apna College. My changes and improvements:
- <ADD YOUR IMPROVEMENT 1>
- <ADD YOUR IMPROVEMENT 2>
- Set up own Supabase backend with RLS, own deployment, fixed typos/bugs, removed third-party branding

## Known limitations
- FaceID login has no liveness detection (a photo of a student could fool it)
- One face embedding per student
