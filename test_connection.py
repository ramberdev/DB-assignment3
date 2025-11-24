"""
Test Database Connection Script
This script helps verify your database connection (local or Neon).
"""

from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get database URL
DATABASE_URL = os.getenv('DATABASE_URL', "postgresql+psycopg2://postgres:1@localhost:5432/caregiver_platform")

# Ensure psycopg2 dialect
if DATABASE_URL.startswith('postgresql://'):
    DATABASE_URL = DATABASE_URL.replace('postgresql://', 'postgresql+psycopg2://', 1)

def test_connection():
    """Test database connection and display info"""
    print("=" * 70)
    print("  DATABASE CONNECTION TEST")
    print("=" * 70)
    print()
    
    # Show connection type
    if 'neon.tech' in DATABASE_URL:
        print("✅ Using Neon Cloud Database")
        # Hide password in output
        safe_url = DATABASE_URL.split('@')[1] if '@' in DATABASE_URL else DATABASE_URL
        print(f"   Host: {safe_url}")
    elif 'localhost' in DATABASE_URL:
        print("✅ Using Local PostgreSQL Database")
        print(f"   Connection: localhost:5432")
    else:
        print("✅ Using Custom Database")
    
    print()
    print("Attempting to connect...")
    
    try:
        # Create engine and test connection
        engine = create_engine(DATABASE_URL)
        
        with engine.connect() as conn:
            # Test query
            result = conn.execute(text("SELECT version();"))
            version = result.fetchone()[0]
            
            print()
            print("✅ CONNECTION SUCCESSFUL!")
            print()
            print(f"PostgreSQL Version:")
            print(f"  {version.split(',')[0]}")
            print()
            
            # Check if tables exist
            result = conn.execute(text("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'public'
                ORDER BY table_name;
            """))
            
            tables = [row[0] for row in result]
            
            if tables:
                print(f"✅ Found {len(tables)} tables:")
                for table in tables:
                    print(f"   - {table}")
                print()
                
                # Count records in each table
                print("Record counts:")
                for table in tables:
                    result = conn.execute(text(f'SELECT COUNT(*) FROM "{table}";'))
                    count = result.fetchone()[0]
                    print(f"   - {table}: {count} records")
            else:
                print("⚠️  No tables found.")
                print("   Run 'python seed_data.py' to create tables and add data.")
            
            print()
            print("=" * 70)
            print("  Your database is ready to use! 🎉")
            print("=" * 70)
            
    except Exception as e:
        print()
        print("❌ CONNECTION FAILED!")
        print()
        print(f"Error: {str(e)}")
        print()
        print("Troubleshooting:")
        print("1. Check your .env file exists and has the correct DATABASE_URL")
        print("2. Verify your database credentials are correct")
        print("3. Ensure your database server is running")
        print("4. For Neon: Check that your project is active (not suspended)")
        print()
        print("See NEON_SETUP.md for detailed setup instructions.")
        print()

if __name__ == "__main__":
    test_connection()

