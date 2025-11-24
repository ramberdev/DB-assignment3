# 🚀 Deploy Flask App to Render

This guide will help you deploy your Flask application to Render with your Neon PostgreSQL database.

## Prerequisites

✅ You already have:
- Flask application in `FlaskApp/` directory
- Neon PostgreSQL database (connection string in `.env` locally)
- All dependencies listed in `requirements.txt`

## 🎯 Step-by-Step Deployment

### Step 1: Push Your Code to GitHub

1. Make sure all files are committed to Git:
```bash
cd /Users/ramberdev/DB-assignment3
git add .
git commit -m "Prepare for Render deployment"
git push origin main
```

### Step 2: Create a Render Account

1. Go to [https://render.com](https://render.com)
2. Sign up using your GitHub account (recommended for easy integration)

### Step 3: Create a New Web Service

1. Click **"New +"** button in the Render dashboard
2. Select **"Web Service"**
3. Connect your GitHub repository:
   - If first time: Click "Configure account" and authorize Render to access your repos
   - Select your repository: `DB-assignment3`
4. Click **"Connect"**

### Step 4: Configure the Web Service

Fill in the following settings:

**Basic Settings:**
- **Name:** `caregiver-platform-flask` (or any name you prefer)
- **Region:** Choose closest to you (e.g., Oregon USA, Frankfurt EU)
- **Branch:** `main`
- **Root Directory:** Leave blank (it's the root of your repo)

**Build & Deploy Settings:**
- **Runtime:** `Python 3`
- **Build Command:**
  ```bash
  ./build.sh
  ```
- **Start Command:**
  ```bash
  cd FlaskApp && gunicorn app:app
  ```

**Instance Type:**
- Select **"Free"** (sufficient for testing and assignment demos)

### Step 5: Add Environment Variables

Scroll down to **"Environment Variables"** section and add:

1. Click **"Add Environment Variable"**
2. **Key:** `DATABASE_URL`
3. **Value:** Your Neon database connection string (from your local `.env` file)
   ```
   postgresql://user:password@ep-xxxxx.region.aws.neon.tech/neondb?sslmode=require
   ```
4. Click **"Add"**

> 🔑 **Important:** Never commit your `.env` file to Git. Only add the DATABASE_URL as an environment variable in Render's dashboard.

### Step 6: Deploy

1. Click **"Create Web Service"** button at the bottom
2. Render will start building your application
3. You can watch the deployment logs in real-time

**Build Process:**
- Install Python dependencies
- Run `seed_data.py` to initialize your database
- Start the Flask app with Gunicorn

**Expected Build Time:** 2-5 minutes

### Step 7: Access Your Application

Once deployment succeeds:

1. You'll see a green **"Live"** badge
2. Your app URL will be shown at the top: `https://your-app-name.onrender.com`
3. Click the URL to access your Flask application!

## 🔍 Verify Deployment

Test these pages:
- **Home:** `https://your-app-name.onrender.com/`
- **Users:** `https://your-app-name.onrender.com/users`
- **Caregivers:** `https://your-app-name.onrender.com/caregivers`
- **Jobs:** `https://your-app-name.onrender.com/jobs`
- **Appointments:** `https://your-app-name.onrender.com/appointments`

## 🐛 Troubleshooting

### Build Fails

**Check the logs** in Render dashboard:
- Click on your service
- Go to "Logs" tab
- Look for error messages

Common issues:
- **Missing dependencies:** Make sure `requirements.txt` is complete
- **Database connection:** Verify your `DATABASE_URL` is correct
- **Build script permission:** The `build.sh` file needs execute permissions

### Database Not Seeding

If the build succeeds but data isn't showing:

**Option A: Re-run seed script manually**
1. Go to your service in Render
2. Click "Shell" tab
3. Run: `python seed_data.py`

**Option B: Check logs**
- Look for any errors during the `seed_data.py` execution in build logs

### App Shows 404 or Errors

1. **Check Start Command:** Make sure it's:
   ```bash
   cd FlaskApp && gunicorn app:app
   ```

2. **Check Logs:** Look for Python errors in the "Logs" tab

3. **Database Connection:** Test if `DATABASE_URL` environment variable is set correctly

## 📋 Important Notes

### Free Tier Limitations

- **Cold Starts:** Your app will spin down after 15 minutes of inactivity
- **First Request:** May take 30-60 seconds to wake up
- **Database:** Neon free tier: 0.5 GB storage, shared compute

### Updating Your App

When you push changes to GitHub:
1. Render automatically detects the push
2. Rebuilds and redeploys your app
3. No manual action needed!

### Database Persistence

- Your Neon database persists across deployments
- Running `build.sh` will **drop and recreate** tables each time
- For production, you'd want to modify `build.sh` to only seed if tables don't exist

### Environment Variables

If you need to update your DATABASE_URL:
1. Go to service settings
2. Environment section
3. Edit the variable
4. Render will automatically redeploy

## 🎉 Success!

Your Flask app should now be live and accessible from anywhere! Share the URL to demonstrate your assignment.

## 📸 For Your Assignment Video

1. Show the Render dashboard with your deployed service
2. Show the public URL and navigate through the app
3. Demonstrate CRUD operations (Create, Read, Update, Delete)
4. Show that data persists with the Neon database

---

**Need Help?**
- Render Docs: https://render.com/docs
- Neon Docs: https://neon.tech/docs
- Check build logs for specific error messages

Good luck with your deployment! 🚀

