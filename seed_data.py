"""
Data Seeding Script for Caregiver Platform
Uses SQLAlchemy ORM to populate the database with test data.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, User, Caregiver, Member, Address, Job, JobApplication, Appointment
from datetime import date, time
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Database connection
DATABASE_URL = os.getenv('DATABASE_URL', "postgresql+psycopg2://postgres:1@localhost:5432/caregiver_platform")

# Ensure the connection string uses psycopg2 dialect
if DATABASE_URL.startswith('postgresql://'):
    DATABASE_URL = DATABASE_URL.replace('postgresql://', 'postgresql+psycopg2://', 1)

engine = create_engine(DATABASE_URL)

# Create session
Session = sessionmaker(bind=engine)


def drop_and_create_tables():
    """Drop all tables and recreate them"""
    print("Dropping existing tables...")
    Base.metadata.drop_all(engine)
    print("Creating tables...")
    Base.metadata.create_all(engine)
    print("Tables created successfully!")


def seed_database():
    """Populate database with test data"""
    session = Session()
    
    try:
        print("\n=== Seeding Users ===")
        users = [
            User(email='arman@gmail.com', given_name='Arman', surname='Armanov', 
                 city='Astana', phone_number='+77771110001', 
                 profile_description='Experienced caregiver', password='pass1'),
            User(email='dias@gmail.com', given_name='Dias', surname='Serikov', 
                 city='Astana', phone_number='+77771110002', 
                 profile_description='Babysitter profile', password='pass2'),
            User(email='karina@gmail.com', given_name='Karina', surname='Suleimenova', 
                 city=None, phone_number='+77771110003', 
                 profile_description='Patient and active', password='pass3'),
            User(email='aliya@gmail.com', given_name='Aliya', surname='Tulegenova', 
                 city='Astana', phone_number='+77771110004', 
                 profile_description='Elderly care needed', password='pass4'),
            User(email='amina@gmail.com', given_name='Amina', surname='Aminova', 
                 city='Astana', phone_number='+77771110005', 
                 profile_description='Mother seeking care', password='pass5'),
            User(email='marat@gmail.com', given_name='Marat', surname='Kassymov', 
                 city='Astana', phone_number='+77771110006', 
                 profile_description='Father of special needs child', password='pass6'),
            User(email='dina@gmail.com', given_name='Dina', surname='Mukasheva', 
                 city='Astana', phone_number='+77771110007', 
                 profile_description='Mother of 2 kids', password='pass7'),
            User(email='alua@gmail.com', given_name='Alua', surname='Beketova', 
                 city=None, phone_number='+77771110008', 
                 profile_description='Babysitter', password='pass8'),
            User(email='zhanel@gmail.com', given_name='Zhanel', surname='Asylova', 
                 city='Astana', phone_number='+77771110009', 
                 profile_description='Part-time helper', password='pass9'),
            User(email='azamat@gmail.com', given_name='Azamat', surname='Turysbek', 
                 city='Astana', phone_number='+77771110010', 
                 profile_description='Looking for care', password='pass10'),
            User(email='timur@gmail.com', given_name='Timur', surname='Yesen', 
                 city='Astana', phone_number='+77771110011', 
                 profile_description='Elderly care needed', password='pass11'),
            User(email='botagoz@gmail.com', given_name='Botagoz', surname='Rakhim', 
                 city=None, phone_number='+77771110012', 
                 profile_description='Babysitter needed', password='pass12'),
            User(email='adel@gmail.com', given_name='Adel', surname='Kenzhe', 
                 city=None, phone_number='+77771110013', 
                 profile_description='Student caregiver', password='pass13'),
            User(email='saule@gmail.com', given_name='Saule', surname='Akhmetova', 
                 city='Astana', phone_number='+77771110014', 
                 profile_description='Needs daytime help', password='pass14'),
            User(email='yerbol@gmail.com', given_name='Yerbol', surname='Nurtay', 
                 city='Astana', phone_number='+77771110015', 
                 profile_description='Caregiver', password='pass15'),
            User(email='nazerke@gmail.com', given_name='Nazerke', surname='Tatykh', 
                 city=None, phone_number='+77771110016', 
                 profile_description='Parent needing help', password='pass16'),
            User(email='baur@gmail.com', given_name='Baur', surname='Seit', 
                 city='Astana', phone_number='+77771110017', 
                 profile_description='Caregiver profile', password='pass17'),
            User(email='aikerim@gmail.com', given_name='Aikerim', surname='Ospanova', 
                 city=None, phone_number='+77771110018', 
                 profile_description='Mom of toddler', password='pass18'),
            User(email='samat@gmail.com', given_name='Samat', surname='Kerimov', 
                 city='Astana', phone_number='+77771110019', 
                 profile_description='Not member/caregiver', password='pass19'),
            User(email='dana@gmail.com', given_name='Dana', surname='Osken', 
                 city='Astana', phone_number='+77771110020', 
                 profile_description='Not member/caregiver', password='pass20'),
        ]
        session.add_all(users)
        session.flush()  # Get user IDs
        print(f"Added {len(users)} users")
        
        print("\n=== Seeding Caregivers ===")
        caregivers = [
            Caregiver(caregiver_user_id=1, photo=None, gender='Male', 
                     caregiving_type='babysitter', hourly_rate=8.50),
            Caregiver(caregiver_user_id=2, photo=None, gender='Male', 
                     caregiving_type='playmate', hourly_rate=9.00),
            Caregiver(caregiver_user_id=3, photo=None, gender='Female', 
                     caregiving_type='elderly', hourly_rate=12.00),
            Caregiver(caregiver_user_id=6, photo=None, gender='Male', 
                     caregiving_type='elderly', hourly_rate=11.00),
            Caregiver(caregiver_user_id=7, photo=None, gender='Female', 
                     caregiving_type='babysitter', hourly_rate=7.50),
            Caregiver(caregiver_user_id=8, photo=None, gender='Female', 
                     caregiving_type='babysitter', hourly_rate=6.50),
            Caregiver(caregiver_user_id=9, photo=None, gender='Female', 
                     caregiving_type='playmate', hourly_rate=15.00),
            Caregiver(caregiver_user_id=10, photo=None, gender='Male', 
                     caregiving_type='elderly', hourly_rate=9.50),
            Caregiver(caregiver_user_id=11, photo=None, gender='Male', 
                     caregiving_type='elderly', hourly_rate=14.00),
            Caregiver(caregiver_user_id=12, photo=None, gender='Female', 
                     caregiving_type='babysitter', hourly_rate=10.00),
        ]
        session.add_all(caregivers)
        print(f"Added {len(caregivers)} caregivers")
        
        print("\n=== Seeding Members ===")
        members = [
            Member(member_user_id=13, house_rules='No smoking.', 
                  dependent_description='Child age 4'),
            Member(member_user_id=14, house_rules='Quiet home.', 
                  dependent_description='Elderly parent'),
            Member(member_user_id=15, house_rules='No pets.', 
                  dependent_description='Disabled adult'),
            Member(member_user_id=16, house_rules='Friendly dog present', 
                  dependent_description='Child age 2'),
            Member(member_user_id=17, house_rules='No alcohol.', 
                  dependent_description='Grandmother'),
            Member(member_user_id=18, house_rules='Clean environment.', 
                  dependent_description='Baby 1 year'),
            Member(member_user_id=19, house_rules='No shoes indoors.', 
                  dependent_description='Child age 6'),
            Member(member_user_id=20, house_rules='Quiet household.', 
                  dependent_description='Elderly father'),
            Member(member_user_id=4, house_rules='No pets.', 
                  dependent_description='Elderly mother'),
            Member(member_user_id=5, house_rules='No loud noises.', 
                  dependent_description='Child with ASD'),
        ]
        session.add_all(members)
        print(f"Added {len(members)} members")
        
        print("\n=== Seeding Addresses ===")
        addresses = [
            Address(member_user_id=13, house_number='12', street='Kabanbay Batyr', town='Astana'),
            Address(member_user_id=14, house_number='77', street='Kabanbay Batyr', town='Astana'),
            Address(member_user_id=15, house_number='103', street='Kabanbay Batyr', town='Astana'),
            Address(member_user_id=16, house_number='22', street='Turan', town='Astana'),
            Address(member_user_id=17, house_number='5', street='Saryarka', town='Astana'),
            Address(member_user_id=18, house_number='10', street='Bokeikhan', town='Astana'),
            Address(member_user_id=19, house_number='44', street='Uly Dala', town='Astana'),
            Address(member_user_id=20, house_number='17', street='Mangilik El', town='Astana'),
            Address(member_user_id=4, house_number='8', street='Abay', town='Astana'),
            Address(member_user_id=5, house_number='3', street='Pushkin', town='Astana'),
        ]
        session.add_all(addresses)
        print(f"Added {len(addresses)} addresses")
        
        print("\n=== Seeding Jobs ===")
        jobs = [
            Job(member_user_id=13, required_caregiving_type='babysitter', 
                other_requirements='soft-spoken and calm', date_posted=date(2025, 1, 5)),
            Job(member_user_id=14, required_caregiving_type='elderly', 
                other_requirements='gentle and patient', date_posted=date(2025, 1, 6)),
            Job(member_user_id=15, required_caregiving_type='playmate', 
                other_requirements=None, date_posted=date(2025, 1, 7)),
            Job(member_user_id=16, required_caregiving_type='babysitter', 
                other_requirements='energetic person', date_posted=date(2025, 1, 8)),
            Job(member_user_id=17, required_caregiving_type='elderly', 
                other_requirements='experienced', date_posted=date(2025, 1, 9)),
            Job(member_user_id=18, required_caregiving_type='babysitter', 
                other_requirements=None, date_posted=date(2025, 1, 10)),
            Job(member_user_id=19, required_caregiving_type='elderly', 
                other_requirements='soft-spoken preferred', date_posted=date(2025, 1, 11)),
            Job(member_user_id=20, required_caregiving_type='playmate', 
                other_requirements=None, date_posted=date(2025, 1, 12)),
            Job(member_user_id=4, required_caregiving_type='elderly', 
                other_requirements='No pets. Must be kind.', date_posted=date(2025, 1, 13)),
            Job(member_user_id=5, required_caregiving_type='elderly', 
                other_requirements='No pets. Soft-spoken.', date_posted=date(2025, 1, 14)),
            Job(member_user_id=13, required_caregiving_type='babysitter', 
                other_requirements=None, date_posted=date(2025, 1, 15)),
            Job(member_user_id=14, required_caregiving_type='playmate', 
                other_requirements='fun attitude', date_posted=date(2025, 1, 16)),
            Job(member_user_id=15, required_caregiving_type='elderly', 
                other_requirements='patient', date_posted=date(2025, 1, 17)),
            Job(member_user_id=16, required_caregiving_type='babysitter', 
                other_requirements='soft-spoken preferred', date_posted=date(2025, 1, 18)),
            Job(member_user_id=17, required_caregiving_type='elderly', 
                other_requirements='strong person needed', date_posted=date(2025, 1, 19)),
        ]
        session.add_all(jobs)
        session.flush()  # Get job IDs
        print(f"Added {len(jobs)} jobs")
        
        print("\n=== Seeding Job Applications ===")
        job_applications = [
            JobApplication(caregiver_user_id=1, job_id=1, date_applied=date(2025, 1, 20)),
            JobApplication(caregiver_user_id=2, job_id=1, date_applied=date(2025, 1, 20)),
            JobApplication(caregiver_user_id=3, job_id=2, date_applied=date(2025, 1, 21)),
            JobApplication(caregiver_user_id=6, job_id=2, date_applied=date(2025, 1, 21)),
            JobApplication(caregiver_user_id=7, job_id=3, date_applied=date(2025, 1, 22)),
            JobApplication(caregiver_user_id=8, job_id=4, date_applied=date(2025, 1, 22)),
            JobApplication(caregiver_user_id=9, job_id=5, date_applied=date(2025, 1, 22)),
            JobApplication(caregiver_user_id=10, job_id=6, date_applied=date(2025, 1, 23)),
            JobApplication(caregiver_user_id=11, job_id=7, date_applied=date(2025, 1, 23)),
            JobApplication(caregiver_user_id=12, job_id=8, date_applied=date(2025, 1, 23)),
            JobApplication(caregiver_user_id=1, job_id=9, date_applied=date(2025, 1, 24)),
            JobApplication(caregiver_user_id=2, job_id=10, date_applied=date(2025, 1, 24)),
            JobApplication(caregiver_user_id=3, job_id=11, date_applied=date(2025, 1, 25)),
            JobApplication(caregiver_user_id=6, job_id=12, date_applied=date(2025, 1, 25)),
            JobApplication(caregiver_user_id=7, job_id=13, date_applied=date(2025, 1, 25)),
        ]
        session.add_all(job_applications)
        print(f"Added {len(job_applications)} job applications")
        
        print("\n=== Seeding Appointments ===")
        appointments = [
            Appointment(caregiver_user_id=1, member_user_id=13, 
                       appointment_date=date(2025, 1, 10), appointment_time=time(9, 0), 
                       work_hours=2.0, status='accepted'),
            Appointment(caregiver_user_id=2, member_user_id=14, 
                       appointment_date=date(2025, 1, 10), appointment_time=time(10, 0), 
                       work_hours=3.5, status='accepted'),
            Appointment(caregiver_user_id=3, member_user_id=15, 
                       appointment_date=date(2025, 1, 11), appointment_time=time(14, 0), 
                       work_hours=1.5, status='accepted'),
            Appointment(caregiver_user_id=6, member_user_id=16, 
                       appointment_date=date(2025, 1, 11), appointment_time=time(15, 0), 
                       work_hours=4.0, status='accepted'),
            Appointment(caregiver_user_id=7, member_user_id=17, 
                       appointment_date=date(2025, 1, 12), appointment_time=time(9, 30), 
                       work_hours=2.5, status='accepted'),
            Appointment(caregiver_user_id=8, member_user_id=18, 
                       appointment_date=date(2025, 1, 12), appointment_time=time(10, 30), 
                       work_hours=3.0, status='pending'),
            Appointment(caregiver_user_id=9, member_user_id=19, 
                       appointment_date=date(2025, 1, 12), appointment_time=time(11, 0), 
                       work_hours=1.0, status='pending'),
            Appointment(caregiver_user_id=10, member_user_id=20, 
                       appointment_date=date(2025, 1, 12), appointment_time=time(12, 0), 
                       work_hours=2.0, status='pending'),
            Appointment(caregiver_user_id=11, member_user_id=13, 
                       appointment_date=date(2025, 1, 13), appointment_time=time(13, 0), 
                       work_hours=1.0, status='completed'),
            Appointment(caregiver_user_id=12, member_user_id=14, 
                       appointment_date=date(2025, 1, 13), appointment_time=time(13, 30), 
                       work_hours=3.5, status='completed'),
            Appointment(caregiver_user_id=1, member_user_id=15, 
                       appointment_date=date(2025, 1, 13), appointment_time=time(14, 0), 
                       work_hours=2.0, status='completed'),
            Appointment(caregiver_user_id=2, member_user_id=16, 
                       appointment_date=date(2025, 1, 14), appointment_time=time(8, 0), 
                       work_hours=1.5, status='cancelled'),
            Appointment(caregiver_user_id=3, member_user_id=17, 
                       appointment_date=date(2025, 1, 14), appointment_time=time(9, 0), 
                       work_hours=2.0, status='cancelled'),
            Appointment(caregiver_user_id=6, member_user_id=18, 
                       appointment_date=date(2025, 1, 14), appointment_time=time(10, 0), 
                       work_hours=10.5, status='accepted'),
            Appointment(caregiver_user_id=7, member_user_id=19, 
                       appointment_date=date(2025, 1, 15), appointment_time=time(11, 0), 
                       work_hours=9.0, status='accepted'),
        ]
        session.add_all(appointments)
        print(f"Added {len(appointments)} appointments")
        
        # Commit all changes
        session.commit()
        print("\n✅ Database seeding completed successfully!")
        
    except Exception as e:
        session.rollback()
        print(f"\n❌ Error during seeding: {e}")
        raise
    finally:
        session.close()


def main():
    """Main function to initialize and seed the database"""
    print("=" * 60)
    print("CAREGIVER PLATFORM DATABASE SEEDING")
    print("=" * 60)
    
    # Drop and recreate tables
    drop_and_create_tables()
    
    # Seed data
    seed_database()
    
    print("\n" + "=" * 60)
    print("Database is ready for use!")
    print("=" * 60)


if __name__ == "__main__":
    main()

