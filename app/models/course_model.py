from app.extensions import db
from datetime import datetime

class Course(db.Model):
    __tablename__ = 'Courses'
    id = db.Column(db.Integer, primary_key=True, nullable=False)
    name = db.Column(db.String(25), nullable=False)
    course_unit = db.Column(db.String(23), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, onupdate=datetime.now)
    
    def __init__(self, id, name, email, address, course_unit):
        self.id = id,
        self.id = name,
        self.course_unit = course_unit
    
    def course_details(self):
        return f"{self.id}, {self.course_unit}, {self.name}, ,{self.created_at}, {self.updated_at}"