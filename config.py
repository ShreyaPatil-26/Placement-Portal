import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "placement_portal_secret_key_2024"
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL") or "sqlite:///placement.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "uploads", "resumes")
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5 MB for resume
    ALLOWED_EXTENSIONS = {"pdf", "doc", "docx"}
