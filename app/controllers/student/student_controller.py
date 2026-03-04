from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.student_model import Student

student_bp = Blueprint('student', __name__, url_prefix='/api/v1/Students')


# Creating Student 
@student_bp.route('/', methods=['POST'])
def create_student():
    data = request.get_json()

    required_fields = ['id', 'first_name', 'last_name', 'contact', 'email']
    if not data or not all(field in data and data[field] for field in required_fields):
        return jsonify({'error': 'All fields are required'}),

    # Check if email or contact already exists (since both are unique in model)
    if Student.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email already exists'}), 

    if Student.query.filter_by(contact=data['contact']).first():
        return jsonify({'error': 'Contact already exists'}),

    student = Student(
        id=data['id'],
        first_name=data['first_name'],
        last_name=data['last_name'],
        contact=data['contact'],
        email=data['email']
    )

    db.session.add(student)
    db.session.commit()

    return jsonify({'message': 'Student created successfully'}),


# Geting All Students 
@student_bp.route('/', methods=['GET'])
def get_students():
    students = Student.query.all()

    students_list = [
        {
            'id': s.id,
            'first_name': s.first_name,
            'last_name': s.last_name,
            'contact': s.contact,
            'email': s.email
        }
        for s in students
    ]

    return jsonify(students_list), 


# Deleting Student by ID 
@student_bp.route('/<int:id>', methods=['DELETE'])
def delete_student(id):
    student = Student.query.get(id)

    if not student:
        return jsonify({'error': 'Student not found'}), 

    db.session.delete(student)
    db.session.commit()

    return jsonify({'message': 'Student deleted successfully'}), 