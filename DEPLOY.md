# 🚀 Deploy to Vercel - Step by Step Guide

## This is a Django Bookstore App (Book Management System)

---

## ✅ Pre-requisites
- [Vercel account](https://vercel.com) (free)
- [GitHub account](https://github.com) (free)
- A PostgreSQL database (free options below)

---

## Step 1: Get a Free PostgreSQL Database

**Option A - Neon (Recommended, free tier):**
1. Go to https://neon.tech → Sign up → Create project
2. Copy the **Connection String** (starts with `postgresql://...`)

**Option B - Supabase (Also free):**
1. Go to https://supabase.com → New project
2. Go to Settings → Database → Connection string → URI

---

## Step 2: Push Code to GitHub
```bash
cd myproject
git init
git add .
git commit -m "Initial commit - bookstore project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

---

## Step 3: Deploy on Vercel
1. Go to https://vercel.com → New Project
2. Import your GitHub repository
3. **Framework Preset**: Other
4. **Root Directory**: leave as `/` (default)
5. Click **Environment Variables** and add:

| Key | Value |
|-----|-------|
| `SECRET_KEY` | `your-long-random-secret-key-here` |
| `DATABASE_URL` | `postgresql://user:pass@host/dbname` |
| `DEBUG` | `False` |

6. Click **Deploy** ✅

---

## Step 4: Create Admin User (First Time Only)
After deployment, go to Vercel → your project → Functions tab → run:

Or use Vercel CLI:
```bash
vercel env pull
python manage.py shell
>>> from mainapp.models import LoginInfo
>>> LoginInfo.objects.create(usertype='admin', username='admin@example.com', password='admin123')
```

Or add admin via the Django admin panel at `/django-admin/`

---

## 🔑 Generate a Secure Secret Key
Run this in Python:
```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

---

## ⚠️ Important Notes
- **Media uploads (book images)** won't persist on Vercel (ephemeral filesystem).
  For production image uploads, integrate **Cloudinary** (free tier available).
- SQLite is only used for **local development**. Production uses PostgreSQL.
- The `/django-admin/` panel is available for superuser management.

---

## Local Development
```bash
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your settings
python manage.py migrate
python manage.py runserver
```
