from app.extensions import db
from datetime import datetime

class Program(db.Model):
    __tablename__ = 'Programs'
    id = db.Column(db.Integer, primary_key=True, nullable=False)
    name = db.Column(db.String(24), nullable=False)
    duration = db.Column(db.Integer, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, onupdate=datetime.now)
    
    def __init__(self, id, name, duration):
        self.id = id
        self.name = name
        self.duration = duration
    
    def program_details(self):
        return f"{self.id} {self.name} {self.duration} {self.created_at} {self.updated_at}"