from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class Admin(db.Model):
    """Pre-existing admin. Cannot register."""
    __tablename__ = "admin"
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    name = db.Column(db.String(100), nullable=False)


class Student(db.Model):
    __tablename__ = "student"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    resume_file = db.Column(db.String(255), nullable=True)  # stored path
    course_branch = db.Column(db.String(100), nullable=False)
    year_of_study = db.Column(db.Integer, nullable=False)
    profile_details = db.Column(db.Text, nullable=True)
    account_status = db.Column(db.String(20), default="Active")  # Active / Blacklisted

    applications = db.relationship("Application", backref="student", lazy=True, cascade="all, delete-orphan")


class Company(db.Model):
    __tablename__ = "company"
    id = db.Column(db.Integer, primary_key=True)
    company_name = db.Column(db.String(200), nullable=False)
    hr_contact = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    website = db.Column(db.String(200), nullable=True)
    password_hash = db.Column(db.String(256), nullable=False)
    description = db.Column(db.Text, nullable=True)
    approval_status = db.Column(db.String(20), default="Pending")  # Pending / Approved / Rejected
    account_status = db.Column(db.String(20), default="Active")  # Active / Blacklisted

    drives = db.relationship("PlacementDrive", backref="company", lazy=True, cascade="all, delete-orphan")


class PlacementDrive(db.Model):
    __tablename__ = "placement_drive"
    id = db.Column(db.Integer, primary_key=True)
    company_id = db.Column(db.Integer, db.ForeignKey("company.id"), nullable=False)
    job_title = db.Column(db.String(200), nullable=False)
    job_description = db.Column(db.Text, nullable=True)
    eligibility_criteria = db.Column(db.Text, nullable=True)
    application_deadline = db.Column(db.Date, nullable=False)
    location = db.Column(db.String(200), nullable=True)
    package_salary = db.Column(db.String(100), nullable=True)
    status = db.Column(db.String(20), default="Pending")  # Pending / Approved / Closed / Rejected

    applications = db.relationship("Application", backref="drive", lazy=True, cascade="all, delete-orphan")


class Application(db.Model):
    __tablename__ = "application"
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("student.id"), nullable=False)
    drive_id = db.Column(db.Integer, db.ForeignKey("placement_drive.id"), nullable=False)
    application_date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default="Applied")  # Applied / Shortlisted / Selected / Rejected

    __table_args__ = (db.UniqueConstraint("student_id", "drive_id", name="unique_student_drive"),)
