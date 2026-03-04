from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.course_model import Course

course_bp = Blueprint('course', __name__, url_prefix='/api/v1/Courses')


# Creating Course
@course_bp.route('/', methods=['POST'])
def create_course():
    data = request.get_json()

    required_fields = ['id', 'name', 'email', 'address', 'course_unit']
    if not data or not all(field in data and data[field] for field in required_fields):
        return jsonify({'error': 'All fields are required'}), 

    if Course.query.filter_by(name=data['name']).first():
        return jsonify({'error': 'Course name already exists'}), 

    course = Course(
        id=data['id'],
        name=data['name'],
        email=data['email'],
        address=data['address'],
        course_unit=data['course_unit']
    )
    db.session.add(course)
    db.session.commit()

    return jsonify({'message': 'Course created successfully'}), 