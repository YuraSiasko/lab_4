from flask import Blueprint, jsonify, request
from app.services.employee_service import EmployeeService

employee_bp = Blueprint('employee', __name__, url_prefix='/api/employees')
employee_service = EmployeeService()


@employee_bp.route('/', methods=['GET'])
def get_employees():
    employees = employee_service.get_all_employees()
    return jsonify(employees)

@employee_bp.route('/', methods=['POST'])
def create_employee():
    data = request.get_json()
    if not all(k in data for k in ('first_name', 'last_name', 'position', 'email', 'department_id')):
        return jsonify({'message': 'Missing required fields'}), 400
        
    new_employee = employee_service.create_employee(data)
    if new_employee:
        return jsonify(new_employee), 201 
    return jsonify({'message': 'Error creating employee'}), 500

@employee_bp.route('/<int:employee_id>', methods=['PUT'])
def update_employee(employee_id):
    data = request.get_json()
    updated_employee = employee_service.update_employee(employee_id, data)
    if updated_employee:
        return jsonify(updated_employee)
    return jsonify({'message': 'Employee not found or update failed'}), 404

@employee_bp.route('/<int:employee_id>', methods=['DELETE'])
def delete_employee(employee_id):
    if employee_service.delete_employee(employee_id):
        return '', 204 
    return jsonify({'message': 'Employee not found'}), 404


@employee_bp.route('/office/<int:office_id>', methods=['GET'])
def get_employees_by_office(office_id):
    employees = employee_service.get_employees_by_office_data(office_id)
    if employees:
        return jsonify(employees)
    return jsonify({'message': f'No employees found for office ID {office_id}'}), 404

@employee_bp.route('/workplace_devices/<int:workplace_id>', methods=['GET'])
def get_devices_by_workplace(workplace_id):
    devices = employee_service.get_devices_by_workplace_data(workplace_id)
    if devices:
        return jsonify(devices)
    return jsonify({'message': f'No devices found for workplace ID {workplace_id}'}), 404

@employee_bp.route('/<int:employee_id>', methods=['GET'])
def get_employee(employee_id):
    employee = employee_service.get_employee_by_id(employee_id)
    if employee:
        return jsonify(employee)
    return jsonify({'message': 'Employee not found'}), 404