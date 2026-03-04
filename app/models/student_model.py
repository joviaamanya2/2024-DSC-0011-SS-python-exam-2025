from app.extensions import db
from datetime import datetime

class Student(db.Model):
    __tablename__ = 'Students'
    id = db.Column(db.Integer, primary_key=True, nullable=False)
    first_name = db.Column(db.String(23), nullable=False)
    last_name = db.Column(db.String(26), nullable=False)
    email = db.Column(db.String(35), nullable=False, unique=True)
    contact = db.Column(db.String(15), nullable=False, unique=True)
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, onupdate=datetime.now)
    
    
    def __init__(self, id, first_name, last_name, contact, email):
        self.id = id
        self.first_name = first_name
        self.last_name = last_name
        self.contact = contact
        self.email = email
    
    def get_full_name(self):
        return f"{self.last_name} {self.first_name}"
    
    def student_details(self):
        return f"{self.id} {self.first_name} {self.last_name} {self.contact} {self.email} {self.created_at} {self.updated_at}"