from app.dao.employee_dao import EmployeeDAO

class EmployeeService:
    def __init__(self):
        self.dao = EmployeeDAO()

    def _to_dto(self, employee_data):
        if not employee_data:
            return None
        return {
            'id': employee_data.get('employee_id'),
            'firstName': employee_data.get('first_name'),
            'lastName': employee_data.get('last_name'),
            'position': employee_data.get('position'),
            'email': employee_data.get('email'),
            'phone': employee_data.get('phone'),
            'departmentId': employee_data.get('department_id')
        }

    def create_employee(self, data):
        new_id = self.dao.create(data)
        if new_id:
            created_employee = self.dao.get_by_id(new_id)
            return self._to_dto(created_employee)
        return None

    def get_all_employees(self):
        employees = self.dao.get_all()
        return [self._to_dto(emp) for emp in employees] 

    def get_employee_by_id(self, employee_id):
        employee = self.dao.get_by_id(employee_id)
        return self._to_dto(employee)

    def update_employee(self, employee_id, data):
        if self.dao.update(employee_id, data):
            updated_employee = self.dao.get_by_id(employee_id)
            return self._to_dto(updated_employee)
        return None

    def delete_employee(self, employee_id):
        return self.dao.delete(employee_id)

    def get_employees_by_office_data(self, office_id):
        return self.dao.get_employees_by_office(office_id)

    def get_devices_by_workplace_data(self, workplace_id):
        return self.dao.get_devices_by_workplace(workplace_id)