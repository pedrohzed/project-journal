from db import db
from flask_login import UserMixin
from datetime import datetime, timezone
from enum import Enum
from werkzeug.security import check_password_hash, generate_password_hash

class DefaultProjectTypes(str, Enum):
    HARDWARE = "hardware"
    WEBSITE = "website"
    AI = "ai"
    

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    
    username = db.Column(db.String(50), unique=True, nullable=False)
    
    name = db.Column(db.String(30), nullable=False)
    
    email = db.Column(db.String(90), unique=True, nullable=False)
    
    password = db.Column(db.String(255), nullable=False)
    
    projects = db.relationship("Project", back_populates="author", lazy=True)
    
    def set_password(self, plain_password: str) -> None:
        self.password = generate_password_hash(plain_password)
        
    def check_password(self, plain_password: str) -> bool:
        return check_password_hash(self.password, plain_password)

class Project(db.Model):
    __tablename__ = 'projects'
    __table_args__ = (db.UniqueConstraint("user_id", "slug", name="uq_project_author_slug"),)
    
    id = db.Column(db.Integer, primary_key=True)
    
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    
    author = db.relationship("User", back_populates="projects")
    
    title = db.Column(db.String(120), nullable=False)
    
    slug = db.Column(db.String(200), nullable=False)
    
    project_type = db.Column(db.String(30), nullable=False)
    
    description = db.Column(db.Text, nullable=False)
    
    image_url = db.Column(db.String(500), nullable=True)    
    
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc),)