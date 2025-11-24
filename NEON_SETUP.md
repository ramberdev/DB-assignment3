# 🚀 Deploying Database to Neon

This guide walks you through deploying your PostgreSQL database to Neon.

## Prerequisites
- Neon account connected to your GitHub account ✅
- Python and pip installed
- This project cloned locally

## Step 1: Install Updated Dependencies

First, install the new dependency for environment variable management:

```bash
cd /Users/ramberdev/DB-assignment3
pip install -r requirements.txt
```

This will install `python-dotenv` along with other dependencies.

## Step 2: Create a New Project on Neon

1. Go to [console.neon.tech](https://console.neon.tech)
2. Click **"New Project"**
3. Configure your project:
   - **Name**: `caregiver-platform` (or your preferred name)
   - **Region**: Choose the region closest to you
   - **PostgreSQL version**: 15 or 16 (recommended)
   - **Compute size**: Leave default (you can adjust later)
4. Click **"Create Project"**

## Step 3: Get Your Connection String

After creating the project, you'll see a connection details page:

1. Look for the **Connection string** section
2. Make sure **"Pooled connection"** is selected (recommended for apps)
3. Copy the connection string - it looks like:
   ```
   postgresql://username:password@ep-xxx-xxx.region.aws.neon.tech/neondb?sslmode=require
   ```

### Important Notes:
- The password is shown only once - save it!
- Neon uses SSL by default (`?sslmode=require`)
- The default database is called `neondb`

## Step 4: Create Environment File

Create a `.env` file in the project root directory:

```bash
cd /Users/ramberdev/DB-assignment3
touch .env
```

Open the `.env` file and add your Neon connection string:

```env
DATABASE_URL=postgresql://your_username:your_password@ep-xxx-xxx.region.aws.neon.tech/neondb?sslmode=require
```

**Replace the placeholder with your actual Neon connection string!**

### Security Note:
The `.env` file contains sensitive credentials. It's already in `.gitignore` and won't be committed to Git.

## Step 5: Test Your Connection

Before proceeding, verify your database connection:

```bash
python test_connection.py
```

You should see:
```
✅ CONNECTION SUCCESSFUL!
PostgreSQL Version: PostgreSQL 15.x ...
⚠️  No tables found.
   Run 'python seed_data.py' to create tables and add data.
```

If you see connection errors, double-check your `.env` file and connection string.

## Step 6: Verify the Configuration

The following files have been updated to read from the `.env` file:
- ✅ `FlaskApp/db.py`
- ✅ `models.py`
- ✅ `seed_data.py`
- ✅ `part2_queries.py`
- ✅ `queries.py`

They will automatically:
1. Load the `DATABASE_URL` from `.env`
2. Fall back to local PostgreSQL if `.env` is not found
3. Convert the connection string to use `psycopg2` dialect

## Step 7: Initialize Your Database on Neon

Run the seed script to create tables and populate data:

```bash
python seed_data.py
```

This will:
- Create all tables on your Neon database
- Insert test data (20 users, 10 caregivers, 10 members, etc.)

You should see output like:
```
Tables created successfully!
Seeding database with test data...
Successfully added 20 users
Successfully added 10 caregivers
Successfully added 10 members
...
Database seeded successfully!
```

### Verify Tables Were Created

Run the connection test again:

```bash
python test_connection.py
```

Now you should see all 7 tables with record counts!

## Step 8: Verify on Neon Console

1. Go back to [console.neon.tech](https://console.neon.tech)
2. Select your project
3. Go to **"Tables"** or **"SQL Editor"** in the left sidebar
4. You should see all 7 tables:
   - user
   - caregiver
   - member
   - address
   - job
   - job_application
   - appointment

## Step 9: Run Your Application

### Test Queries

```bash
python part2_queries.py
```

### Run Flask Web App

```bash
cd FlaskApp
python app.py
```

Then open: `http://localhost:5000`

## 🎉 Success!

Your database is now running on Neon! All your data is in the cloud.

## Troubleshooting

### Error: "could not connect to server"
- Check that your connection string is correct
- Verify that your Neon project is active (not suspended)
- Check your internet connection

### Error: "password authentication failed"
- Verify the password in your `.env` file
- Try regenerating the password in Neon console

### Error: "SSL connection required"
- Make sure your connection string includes `?sslmode=require`
- Neon requires SSL connections

### Error: "relation does not exist"
- Run `python seed_data.py` to create tables
- Check that you're connected to the correct database

### .env file not working
- Make sure the file is named exactly `.env` (not `.env.txt`)
- Ensure it's in the project root: `/Users/ramberdev/DB-assignment3/.env`
- Check that there are no spaces around the `=` sign

## Additional Tips

### View Connection Details
At any time, you can view your connection details in Neon:
1. Go to your project dashboard
2. Click on "Connection Details" or "Dashboard"
3. Copy the connection string

### Monitor Database Usage
- **Dashboard**: See storage, compute, and connection metrics
- **Query history**: Track all SQL queries
- **Branches**: Neon supports Git-like database branches (great for testing!)

### Database Backups
Neon automatically backs up your database. You can also:
- Use branches for point-in-time copies
- Export data via SQL dumps
- Use the Neon API for programmatic backups

### Cost Considerations
- Neon has a generous free tier
- Your database will auto-suspend after inactivity (saves compute)
- First request after suspension may be slower (cold start)

## Switching Back to Local Database

To switch back to local PostgreSQL:

1. Rename or remove the `.env` file:
   ```bash
   mv .env .env.backup
   ```

2. The application will use the default local connection:
   ```
   postgresql+psycopg2://postgres:1@localhost:5432/caregiver_platform
   ```

## Environment Variables for Production

For production deployments (e.g., Heroku, Vercel, Railway):

1. Don't commit `.env` file
2. Set the `DATABASE_URL` environment variable in your hosting platform
3. Your app will automatically pick it up

## Next Steps

Consider:
- Setting up database branches for testing
- Configuring connection pooling
- Setting up monitoring and alerts
- Exploring Neon's API for programmatic access

---

**Happy coding! 🎉**

