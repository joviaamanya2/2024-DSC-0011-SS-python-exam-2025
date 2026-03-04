from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.program_model import Program

program_bp = Blueprint('program', __name__, url_prefix='/api/v1/Programs')


# Creating Program 
@program_bp.route('/', methods=['POST'])
def create_program():
    data = request.get_json()

    required_fields = ['id', 'name', 'duration']
    if not data or not all(field in data and data[field] for field in required_fields):
        return jsonify({'error': 'All fields are required'}), 

    if Program.query.filter_by(name=data['name']).first():
        return jsonify({'error': 'Program name already exists'}), 

    program = Program(
        id=data['id'],
        name=data['name'],
        duration=data['duration']
    )
    db.session.add(program)
    db.session.commit()

    return jsonify({'message': 'Program created successfully'}), 


# Updating Program 
@program_bp.route('/<int:id>', methods=['PUT'])
def update_program(id):
    program = Program.query.get(id)
    if not program:
        return jsonify({'error': 'Program not found'}), 

    data = request.get_json()

    #Updating by admin
    program.name = data.get('name', program.name)
    program.duration = data.get('duration', program.duration)

    db.session.commit()
    return jsonify({'message': 'Program updated successfully'}), 