# Caregiver Platform - Database Management System

## Project Overview
This is a complete database management system for an Online Caregivers Platform, built for CSCI 341 Assignment 3. The project uses Python, SQLAlchemy ORM, PostgreSQL, and Flask.

## ☁️ Cloud Database Deployment

**NEW:** This project now supports **Neon** cloud database deployment!

- 📖 **Quick Start**: [QUICK_START_NEON.md](QUICK_START_NEON.md) - Deploy in 5 minutes
- 📚 **Full Guide**: [NEON_SETUP.md](NEON_SETUP.md) - Complete setup instructions
- 🧪 **Test Connection**: Run `python test_connection.py` to verify setup

The application automatically uses your Neon database when configured, with zero code changes required!

## 📁 Project Structure

```
DB-assignment3/
├── requirements.txt          # Python dependencies
├── models.py                 # SQLAlchemy ORM models (NEW)
├── seed_data.py             # Database seeding script using ORM (NEW)
├── part2_queries.py         # Part 2 queries using ORM (NEW)
├── queries.py               # Original queries using raw SQL (FIXED)
├── schema.sql               # Database schema definition
├── FlaskApp/
│   ├── app.py              # Flask application (UPDATED with home page)
│   ├── db.py               # Database connection
│   ├── routes/             # Route handlers for each entity
│   └── templates/          # HTML templates
│       └── index.html      # New home page (NEW)
└── README.md               # This file
```

## 🚀 Getting Started

### 1. Install Dependencies

```bash
cd /Users/ramberdev/DB-assignment3
pip install -r requirements.txt
```

### 2. Configure Database Connection

The project now supports both **local PostgreSQL** and **Neon cloud database**.

#### Option A: Use Neon (Recommended for Cloud Deployment) ☁️

Follow the detailed guide in **[NEON_SETUP.md](NEON_SETUP.md)** for step-by-step instructions.

Quick start:
1. Create a project on [Neon](https://console.neon.tech)
2. Copy your connection string
3. Create a `.env` file in the project root:
   ```env
   DATABASE_URL=postgresql://user:pass@ep-xxx.region.aws.neon.tech/neondb?sslmode=require
   ```
4. Run `python seed_data.py` to initialize

#### Option B: Use Local PostgreSQL

If you don't create a `.env` file, the project uses the default local database:
```
postgresql+psycopg2://postgres:1@localhost:5432/caregiver_platform
```

Make sure PostgreSQL is installed and running locally.

### 3. Initialize and Seed the Database

Run the seeding script to create tables and populate data:

```bash
python seed_data.py
```

This will:
- Drop all existing tables (if any)
- Create all tables from the ORM models
- Insert test data (20 users, 10 caregivers, 10 members, etc.)

### 4. Run Part 2 Queries

Execute all required queries using SQLAlchemy ORM:

```bash
python part2_queries.py
```

This script demonstrates:
- **Update queries**: Phone number update, commission calculations
- **Delete queries**: Delete jobs by member, delete members by address
- **Simple queries**: Accepted appointments, soft-spoken jobs, babysitter hours, etc.
- **Complex queries**: Applicant counts, total hours, average pay, above-average earners
- **Derived attributes**: Total cost calculations
- **View operations**: Job applications with applicant details

### 5. Run the Web Application

Start the Flask web server:

```bash
cd FlaskApp
python app.py
```

Then open your browser to: `http://localhost:5000`

The web app provides CRUD operations for:
- Users
- Caregivers
- Members
- Addresses
- Jobs
- Job Applications
- Appointments

## 📊 Database Schema

The database consists of 7 tables:

1. **USER** - All platform users
2. **CAREGIVER** - Users who provide caregiving services
3. **MEMBER** - Users seeking caregiving services
4. **ADDRESS** - Member addresses
5. **JOB** - Job postings by members
6. **JOB_APPLICATION** - Applications from caregivers to jobs
7. **APPOINTMENT** - Scheduled appointments

## ✅ What's New / Fixed

### New Files Created:
1. **requirements.txt** - Contains all Python dependencies
2. **models.py** - SQLAlchemy ORM models using modern DeclarativeBase
3. **seed_data.py** - Database initialization and seeding using ORM
4. **part2_queries.py** - All Part 2 queries implemented with ORM
5. **FlaskApp/templates/index.html** - Beautiful home page with cards for each entity

### Files Fixed:
1. **queries.py**:
   - Fixed sequential update issue in commission calculation (now uses CASE statement)
   - Fixed babysitter work hours query (now correctly filters by caregiver type)
   
2. **FlaskApp/app.py**:
   - Changed home route to render proper landing page instead of redirect

## 🎯 Assignment Requirements Checklist

### Part 1: Database Schema ✅
- [x] Modern SQLAlchemy ORM models with DeclarativeBase
- [x] All 7 tables defined with correct relationships
- [x] Primary keys and foreign keys properly configured
- [x] Cascade delete behaviors implemented

### Part 2: Data Seeding ✅
- [x] At least 10 instances per table
- [x] Specific test data included:
  - Arman Armanov (for phone update)
  - Amina Aminova with jobs (for deletion)
  - Members on Kabanbay Batyr street (for deletion)
  - Jobs with 'soft-spoken' requirements
  - Caregivers of types: babysitter, playmate, elderly
  - Accepted appointments
  - Members in Astana with "No pets" rule looking for elderly care
  - Various hourly rates for commission testing

### Part 2: Queries ✅
All queries implemented using SQLAlchemy ORM:

**Update Statements:**
- [x] Update Arman Armanov's phone to +77773414141
- [x] Add commission to caregiver rates (fixed with CASE statement)

**Delete Statements:**
- [x] Delete jobs posted by Amina Aminova
- [x] Delete members living on Kabanbay Batyr street

**Simple Queries:**
- [x] Caregiver and member names for accepted appointments
- [x] Jobs containing 'soft-spoken' in requirements
- [x] Work hours for babysitter appointments
- [x] Members seeking elderly care in Astana with "No pets" rule

**Complex Queries:**
- [x] Count applicants per job (aggregation with join)
- [x] Total hours per caregiver for accepted appointments
- [x] Average pay per caregiver
- [x] Caregivers earning above average (nested query)

**Derived Attribute:**
- [x] Total cost calculation (hours × rate)

**View Operation:**
- [x] Job applications with applicant details

### Part 3: Web Application ✅
- [x] Flask framework
- [x] Home page with navigation
- [x] CRUD operations for Jobs
- [x] CRUD operations for Caregivers
- [x] CRUD operations for Members
- [x] CRUD operations for Appointments
- [x] HTML templates
- [x] Database connectivity

## 📝 Usage Notes

### Running Queries Script
- The `part2_queries.py` script modifies the database (updates and deletes)
- You may want to re-run `seed_data.py` after running queries to restore original data
- Each query section prints formatted results to console

### Web Application
- The Flask app uses raw SQL (as originally implemented)
- Future enhancement: Convert Flask routes to use ORM models
- All CRUD operations work correctly with the existing implementation

### Data Consistency
- Foreign key constraints ensure referential integrity
- CASCADE delete operations handle related records automatically
- The ORM models have proper relationships configured

## 🔧 Troubleshooting

**Database Connection Error:**
- Ensure PostgreSQL is running
- Verify database credentials in connection strings
- Create database if it doesn't exist: `createdb caregiver_platform`

**Import Errors:**
- Make sure you've installed requirements: `pip install -r requirements.txt`
- Use a virtual environment if needed

**Port 5000 Already in Use:**
- Change port in `FlaskApp/app.py`: `app.run(debug=True, port=5001)`

## 📚 Key Technologies

- **Python 3.x**
- **SQLAlchemy 2.x** - Modern ORM with DeclarativeBase
- **PostgreSQL** - Relational database
- **Flask** - Web framework
- **psycopg2** - PostgreSQL adapter

## 👨‍💻 Development

To reset the database and start fresh:
```bash
python seed_data.py
```

To test specific queries:
```python
# Edit part2_queries.py and comment out unwanted sections in main()
python part2_queries.py
```

## 📹 Video Recording Tips

For your assignment video:
1. Show the database schema in models.py
2. Run seed_data.py to demonstrate initialization
3. Run part2_queries.py to show all queries working
4. Start the Flask app and demonstrate CRUD operations
5. Navigate through different pages showing the functionality

---

**Assignment:** CSCI 341 - Database Management Systems  
**Project:** Assignment 3 - Online Caregivers Platform  
**Date:** November 2025

