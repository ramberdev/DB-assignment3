# ⚡ Quick Start: Deploy to Neon in 5 Minutes

## ✅ Checklist

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 2️⃣ Create Neon Project
- Go to [console.neon.tech](https://console.neon.tech)
- Click "New Project"
- Name it: `caregiver-platform`
- Copy your connection string

### 3️⃣ Create .env File
```bash
# In project root: /Users/ramberdev/DB-assignment3/
touch .env
```

Add your connection string to `.env`:
```
DATABASE_URL=postgresql://user:pass@ep-xxx.neon.tech/neondb?sslmode=require
```

### 4️⃣ Test Connection
```bash
python test_connection.py
```
Should see: ✅ CONNECTION SUCCESSFUL!

### 5️⃣ Initialize Database
```bash
python seed_data.py
```
Creates tables and adds test data.

### 6️⃣ Run Application
```bash
cd FlaskApp
python app.py
```
Open: http://localhost:5000

## 🎉 Done!

Your database is now running on Neon!

---

📖 For detailed instructions, see **[NEON_SETUP.md](NEON_SETUP.md)**

