"""
Part 2 Queries - Using SQLAlchemy ORM
Implements all required update, delete, simple, and complex queries.
"""

from sqlalchemy import create_engine, func, case, and_
from sqlalchemy.orm import sessionmaker
from models import User, Caregiver, Member, Address, Job, JobApplication, Appointment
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
Session = sessionmaker(bind=engine)


def print_section(title):
    """Print a formatted section header"""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)


def print_results(results, description="Results"):
    """Print query results in a formatted way"""
    print(f"\n{description}:")
    if not results:
        print("  (No results)")
        return
    
    for i, result in enumerate(results, 1):
        if hasattr(result, '__dict__'):
            # If it's an ORM object
            print(f"  {i}. {result}")
        elif isinstance(result, tuple):
            # If it's a tuple (from query with specific columns)
            print(f"  {i}. {result}")
        else:
            # Single value
            print(f"  {i}. {result}")
    print()


# =============================================================================
# UPDATE QUERIES
# =============================================================================

def update_arman_phone():
    """Update the phone number of Arman Armanov to +77773414141"""
    print_section("UPDATE 1: Update Arman Armanov's phone number")
    
    session = Session()
    try:
        user = session.query(User).filter(
            User.given_name == 'Arman',
            User.surname == 'Armanov'
        ).first()
        
        if user:
            old_phone = user.phone_number
            user.phone_number = '+77773414141'
            session.commit()
            print(f"✅ Updated Arman Armanov's phone:")
            print(f"   Old: {old_phone}")
            print(f"   New: {user.phone_number}")
        else:
            print("❌ Arman Armanov not found")
    finally:
        session.close()


def update_caregiver_rates():
    """
    Update Caregivers' hourly rate:
    - Add $0.3 commission if rate < $10
    - Add 10% commission if rate >= $10
    Using a single CASE statement to avoid sequential update issues
    """
    print_section("UPDATE 2: Update caregiver hourly rates with commission")
    
    session = Session()
    try:
        # First, show current rates
        caregivers = session.query(Caregiver).join(User).all()
        print("Before update:")
        for cg in caregivers:
            print(f"  {cg.user.given_name} {cg.user.surname}: ${cg.hourly_rate}")
        
        # Update using CASE to handle both conditions in one query
        session.query(Caregiver).update(
            {
                Caregiver.hourly_rate: case(
                    (Caregiver.hourly_rate < 10, Caregiver.hourly_rate + 0.3),
                    else_=Caregiver.hourly_rate * 1.10
                )
            },
            synchronize_session='fetch'
        )
        session.commit()
        
        # Show updated rates
        caregivers = session.query(Caregiver).join(User).all()
        print("\nAfter update:")
        for cg in caregivers:
            print(f"  {cg.user.given_name} {cg.user.surname}: ${cg.hourly_rate}")
        
        print("\n✅ Caregiver rates updated successfully")
    finally:
        session.close()


# =============================================================================
# DELETE QUERIES
# =============================================================================

def delete_amina_jobs():
    """Delete all jobs posted by Amina Aminova"""
    print_section("DELETE 1: Delete jobs posted by Amina Aminova")
    
    session = Session()
    try:
        # Find Amina's user_id
        amina = session.query(User).filter(
            User.given_name == 'Amina',
            User.surname == 'Aminova'
        ).first()
        
        if amina and amina.member:
            # Count jobs before deletion
            jobs_count = session.query(Job).filter(
                Job.member_user_id == amina.member.member_user_id
            ).count()
            
            # Delete jobs
            session.query(Job).filter(
                Job.member_user_id == amina.member.member_user_id
            ).delete(synchronize_session='fetch')
            
            session.commit()
            print(f"✅ Deleted {jobs_count} job(s) posted by Amina Aminova")
        else:
            print("❌ Amina Aminova not found or is not a member")
    finally:
        session.close()


def delete_kabanbay_batyr_members():
    """Delete all members who live on Kabanbay Batyr street"""
    print_section("DELETE 2: Delete members living on Kabanbay Batyr street")
    
    session = Session()
    try:
        # Find addresses on Kabanbay Batyr
        addresses = session.query(Address).filter(
            Address.street == 'Kabanbay Batyr'
        ).all()
        
        member_ids = [addr.member_user_id for addr in addresses]
        count = len(member_ids)
        
        if member_ids:
            # Show members before deletion
            members = session.query(Member).join(User).filter(
                Member.member_user_id.in_(member_ids)
            ).all()
            
            print("Members to be deleted:")
            for m in members:
                print(f"  - {m.user.given_name} {m.user.surname} (ID: {m.member_user_id})")
            
            # Delete members (cascade will delete addresses)
            session.query(Member).filter(
                Member.member_user_id.in_(member_ids)
            ).delete(synchronize_session='fetch')
            
            session.commit()
            print(f"\n✅ Deleted {count} member(s) from Kabanbay Batyr street")
        else:
            print("❌ No members found on Kabanbay Batyr street")
    finally:
        session.close()


# =============================================================================
# SIMPLE QUERIES
# =============================================================================

def query_accepted_appointments():
    """Select caregiver and member names for accepted appointments"""
    print_section("SIMPLE QUERY 1: Accepted appointments (caregiver & member names)")
    
    session = Session()
    try:
        results = session.query(
            User.given_name.label('caregiver_name'),
            User.surname.label('caregiver_surname'),
            func.concat(User.given_name, ' ', User.surname).label('member_name')
        ).select_from(Appointment)\
         .join(Caregiver, Appointment.caregiver_user_id == Caregiver.caregiver_user_id)\
         .join(User, Caregiver.caregiver_user_id == User.user_id)\
         .join(Member, Appointment.member_user_id == Member.member_user_id)\
         .filter(Appointment.status == 'accepted')\
         .all()
        
        # Better query with proper aliasing
        from sqlalchemy.orm import aliased
        CaregiverUser = aliased(User)
        MemberUser = aliased(User)
        
        results = session.query(
            CaregiverUser.given_name.label('caregiver_first'),
            CaregiverUser.surname.label('caregiver_last'),
            MemberUser.given_name.label('member_first'),
            MemberUser.surname.label('member_last')
        ).select_from(Appointment)\
         .join(Caregiver, Appointment.caregiver_user_id == Caregiver.caregiver_user_id)\
         .join(CaregiverUser, Caregiver.caregiver_user_id == CaregiverUser.user_id)\
         .join(Member, Appointment.member_user_id == Member.member_user_id)\
         .join(MemberUser, Member.member_user_id == MemberUser.user_id)\
         .filter(Appointment.status == 'accepted')\
         .all()
        
        print("Accepted appointments:")
        for row in results:
            print(f"  Caregiver: {row.caregiver_first} {row.caregiver_last} | "
                  f"Member: {row.member_first} {row.member_last}")
        
        print(f"\nTotal: {len(results)} accepted appointment(s)")
    finally:
        session.close()


def query_soft_spoken_jobs():
    """List job_ids that contain 'soft-spoken' in other_requirements"""
    print_section("SIMPLE QUERY 2: Jobs with 'soft-spoken' requirement")
    
    session = Session()
    try:
        jobs = session.query(Job).filter(
            Job.other_requirements.ilike('%soft-spoken%')
        ).all()
        
        print("Jobs with 'soft-spoken' in requirements:")
        for job in jobs:
            print(f"  Job ID: {job.job_id}")
            print(f"    Type: {job.required_caregiving_type}")
            print(f"    Requirements: {job.other_requirements}")
            print()
        
        print(f"Total: {len(jobs)} job(s)")
    finally:
        session.close()


def query_babysitter_work_hours():
    """List work hours of appointments where caregiver is a babysitter"""
    print_section("SIMPLE QUERY 3: Work hours for babysitter appointments")
    
    session = Session()
    try:
        results = session.query(
            Appointment.appointment_id,
            Appointment.work_hours,
            User.given_name,
            User.surname,
            Caregiver.caregiving_type
        ).join(Caregiver, Appointment.caregiver_user_id == Caregiver.caregiver_user_id)\
         .join(User, Caregiver.caregiver_user_id == User.user_id)\
         .filter(Caregiver.caregiving_type == 'babysitter')\
         .all()
        
        print("Babysitter appointment work hours:")
        for row in results:
            print(f"  Appointment {row.appointment_id}: {row.work_hours} hours "
                  f"(Caregiver: {row.given_name} {row.surname})")
        
        print(f"\nTotal: {len(results)} babysitter appointment(s)")
    finally:
        session.close()


def query_elderly_care_astana():
    """
    List members looking for Elderly Care in Astana 
    with "No pets" in house_rules
    """
    print_section("SIMPLE QUERY 4: Members seeking elderly care in Astana (No pets)")
    
    session = Session()
    try:
        results = session.query(
            Job.job_id,
            User.given_name,
            User.surname,
            User.city,
            Member.house_rules,
            Job.required_caregiving_type,
            Job.other_requirements
        ).join(Member, Job.member_user_id == Member.member_user_id)\
         .join(User, Member.member_user_id == User.user_id)\
         .filter(
            Job.required_caregiving_type == 'elderly',
            User.city == 'Astana',
            Member.house_rules.ilike('%No pets%')
        ).all()
        
        print("Members looking for elderly care in Astana with 'No pets' rule:")
        for row in results:
            print(f"  Job ID: {row.job_id}")
            print(f"    Member: {row.given_name} {row.surname}")
            print(f"    City: {row.city}")
            print(f"    House Rules: {row.house_rules}")
            print(f"    Other Requirements: {row.other_requirements}")
            print()
        
        print(f"Total: {len(results)} matching job(s)")
    finally:
        session.close()


# =============================================================================
# COMPLEX QUERIES
# =============================================================================

def query_applicant_count():
    """Count the number of applicants for each job posted by a member"""
    print_section("COMPLEX QUERY 1: Applicant count per job")
    
    session = Session()
    try:
        results = session.query(
            Job.job_id,
            User.given_name,
            User.surname,
            Job.required_caregiving_type,
            func.count(JobApplication.caregiver_user_id).label('applicant_count')
        ).join(Member, Job.member_user_id == Member.member_user_id)\
         .join(User, Member.member_user_id == User.user_id)\
         .outerjoin(JobApplication, Job.job_id == JobApplication.job_id)\
         .group_by(Job.job_id, User.given_name, User.surname, Job.required_caregiving_type)\
         .order_by(Job.job_id)\
         .all()
        
        print("Applicants per job:")
        for row in results:
            print(f"  Job {row.job_id} ({row.required_caregiving_type}) by "
                  f"{row.given_name} {row.surname}: {row.applicant_count} applicant(s)")
        
        print(f"\nTotal: {len(results)} job(s)")
    finally:
        session.close()


def query_total_hours_per_caregiver():
    """Calculate total hours spent by caregivers for accepted appointments"""
    print_section("COMPLEX QUERY 2: Total hours per caregiver (accepted appointments)")
    
    session = Session()
    try:
        results = session.query(
            Caregiver.caregiver_user_id,
            User.given_name,
            User.surname,
            func.sum(Appointment.work_hours).label('total_hours')
        ).join(User, Caregiver.caregiver_user_id == User.user_id)\
         .join(Appointment, Caregiver.caregiver_user_id == Appointment.caregiver_user_id)\
         .filter(Appointment.status == 'accepted')\
         .group_by(Caregiver.caregiver_user_id, User.given_name, User.surname)\
         .order_by(Caregiver.caregiver_user_id)\
         .all()
        
        print("Total hours worked (accepted appointments):")
        for row in results:
            print(f"  {row.given_name} {row.surname} (ID: {row.caregiver_user_id}): "
                  f"{row.total_hours} hours")
        
        print(f"\nTotal caregivers with accepted appointments: {len(results)}")
    finally:
        session.close()


def query_average_pay():
    """Calculate the average pay of caregivers based on accepted appointments"""
    print_section("COMPLEX QUERY 3: Average pay per caregiver (accepted appointments)")
    
    session = Session()
    try:
        results = session.query(
            Caregiver.caregiver_user_id,
            User.given_name,
            User.surname,
            func.avg(Caregiver.hourly_rate * Appointment.work_hours).label('avg_pay')
        ).join(User, Caregiver.caregiver_user_id == User.user_id)\
         .join(Appointment, Caregiver.caregiver_user_id == Appointment.caregiver_user_id)\
         .filter(Appointment.status == 'accepted')\
         .group_by(Caregiver.caregiver_user_id, User.given_name, User.surname)\
         .order_by(Caregiver.caregiver_user_id)\
         .all()
        
        print("Average pay per appointment:")
        for row in results:
            print(f"  {row.given_name} {row.surname} (ID: {row.caregiver_user_id}): "
                  f"${row.avg_pay:.2f}")
        
        print(f"\nTotal caregivers: {len(results)}")
    finally:
        session.close()


def query_above_average_earners():
    """
    List caregivers who earn above average based on accepted appointments
    (nested query)
    """
    print_section("COMPLEX QUERY 4: Caregivers earning above average (nested query)")
    
    session = Session()
    try:
        # Subquery: Calculate overall average earnings per appointment
        avg_earnings = session.query(
            func.avg(Appointment.work_hours * Caregiver.hourly_rate).label('overall_avg')
        ).join(Caregiver, Appointment.caregiver_user_id == Caregiver.caregiver_user_id)\
         .filter(Appointment.status == 'accepted')\
         .scalar()
        
        print(f"Overall average earnings per appointment: ${avg_earnings:.2f}\n")
        
        # Main query: Find caregivers with total earnings above average
        results = session.query(
            Caregiver.caregiver_user_id,
            User.given_name,
            User.surname,
            func.sum(Appointment.work_hours * Caregiver.hourly_rate).label('total_earnings')
        ).join(User, Caregiver.caregiver_user_id == User.user_id)\
         .join(Appointment, Caregiver.caregiver_user_id == Appointment.caregiver_user_id)\
         .filter(Appointment.status == 'accepted')\
         .group_by(Caregiver.caregiver_user_id, User.given_name, User.surname)\
         .having(func.sum(Appointment.work_hours * Caregiver.hourly_rate) > avg_earnings)\
         .order_by(func.sum(Appointment.work_hours * Caregiver.hourly_rate).desc())\
         .all()
        
        print("Caregivers earning above average:")
        for row in results:
            print(f"  {row.given_name} {row.surname} (ID: {row.caregiver_user_id}): "
                  f"${row.total_earnings:.2f}")
        
        print(f"\nTotal: {len(results)} caregiver(s) above average")
    finally:
        session.close()


# =============================================================================
# DERIVED ATTRIBUTE
# =============================================================================

def query_total_cost():
    """Calculate the total cost (hours * rate) for all accepted appointments"""
    print_section("DERIVED ATTRIBUTE: Total cost per caregiver (accepted appointments)")
    
    session = Session()
    try:
        results = session.query(
            Caregiver.caregiver_user_id,
            User.given_name,
            User.surname,
            func.sum(Appointment.work_hours * Caregiver.hourly_rate).label('total_cost')
        ).join(User, Caregiver.caregiver_user_id == User.user_id)\
         .join(Appointment, Caregiver.caregiver_user_id == Appointment.caregiver_user_id)\
         .filter(Appointment.status == 'accepted')\
         .group_by(Caregiver.caregiver_user_id, User.given_name, User.surname)\
         .order_by(func.sum(Appointment.work_hours * Caregiver.hourly_rate).desc())\
         .all()
        
        print("Total cost to pay each caregiver (accepted appointments):")
        total_all = 0
        for row in results:
            print(f"  {row.given_name} {row.surname}: ${row.total_cost:.2f}")
            total_all += float(row.total_cost)
        
        print(f"\nGrand Total: ${total_all:.2f}")
        print(f"Number of caregivers: {len(results)}")
    finally:
        session.close()


# =============================================================================
# VIEW OPERATION
# =============================================================================

def view_job_applicants():
    """
    Create and query a view showing all job applications with applicant names
    Note: SQLAlchemy doesn't have direct view support, so we simulate it with a query
    """
    print_section("VIEW: Job applications with applicant details")
    
    session = Session()
    try:
        # This simulates a view in SQLAlchemy
        results = session.query(
            JobApplication.job_id,
            JobApplication.date_applied,
            User.given_name.label('caregiver_name'),
            User.surname.label('caregiver_surname'),
            Caregiver.caregiving_type,
            Job.required_caregiving_type.label('job_type')
        ).join(Caregiver, JobApplication.caregiver_user_id == Caregiver.caregiver_user_id)\
         .join(User, Caregiver.caregiver_user_id == User.user_id)\
         .join(Job, JobApplication.job_id == Job.job_id)\
         .order_by(JobApplication.job_id, JobApplication.date_applied)\
         .all()
        
        print("Job Applications with Applicant Details:")
        current_job = None
        for row in results:
            if current_job != row.job_id:
                if current_job is not None:
                    print()
                current_job = row.job_id
                print(f"  Job {row.job_id} (seeking: {row.job_type}):")
            
            print(f"    - {row.caregiver_name} {row.caregiver_surname} "
                  f"({row.caregiving_type}) - Applied: {row.date_applied}")
        
        print(f"\n\nTotal applications: {len(results)}")
    finally:
        session.close()


# =============================================================================
# MAIN EXECUTION
# =============================================================================

def main():
    """Execute all queries"""
    print("\n" + "=" * 70)
    print("  CAREGIVER PLATFORM - PART 2 QUERIES (SQLAlchemy ORM)")
    print("=" * 70)
    
    # Update Queries
    update_arman_phone()
    update_caregiver_rates()
    
    # Delete Queries
    delete_amina_jobs()
    delete_kabanbay_batyr_members()
    
    # Simple Queries
    query_accepted_appointments()
    query_soft_spoken_jobs()
    query_babysitter_work_hours()
    query_elderly_care_astana()
    
    # Complex Queries
    query_applicant_count()
    query_total_hours_per_caregiver()
    query_average_pay()
    query_above_average_earners()
    
    # Derived Attribute
    query_total_cost()
    
    # View
    view_job_applicants()
    
    print("\n" + "=" * 70)
    print("  ALL QUERIES COMPLETED")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()

