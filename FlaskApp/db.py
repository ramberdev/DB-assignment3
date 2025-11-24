from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get database URL from environment variable or use default local database
DATABASE_URL = os.getenv('DATABASE_URL', "postgresql+psycopg2://postgres:1@localhost:5432/caregiver_platform")

# Ensure the connection string uses psycopg2 dialect
if DATABASE_URL.startswith('postgresql://'):
    DATABASE_URL = DATABASE_URL.replace('postgresql://', 'postgresql+psycopg2://', 1)

engine = create_engine(DATABASE_URL)