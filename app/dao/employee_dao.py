import pymysql
from flask import current_app 

class EmployeeDAO:
    
    def get_db_connection(self):
        config = current_app.config 
        return pymysql.connect(
            host=config['MYSQL_HOST'],
            user=config['MYSQL_USER'],
            password=config['MYSQL_PASSWORD'],
            db=config['MYSQL_DB'],
            cursorclass=pymysql.cursors.DictCursor 
        )

    def create(self, data):
        conn = self.get_db_connection()
        cursor = conn.cursor()
        sql = """
            INSERT INTO employee 
            (first_name, last_name, position, email, phone, department_id) 
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        try:
            cursor.execute(sql, (
                data['first_name'], data['last_name'], data['position'], 
                data['email'], data['phone'], data.get('department_id')
            ))
            conn.commit()
            return cursor.lastrowid
        except Exception as e:
            print(f"Error creating employee: {e}")
            conn.rollback() 
            return None
        finally:
            cursor.close()
            conn.close() 

    def get_all(self):
        conn = self.get_db_connection()
        cursor = conn.cursor()
        sql = "SELECT * FROM employee"
        try:
            cursor.execute(sql)
            employees = cursor.fetchall()
            return employees
        except Exception as e:
            print(f"Error getting all employees: {e}")
            return []
        finally:
            cursor.close()
            conn.close()

    def get_by_id(self, employee_id):
        conn = self.get_db_connection()
        cursor = conn.cursor()
        sql = "SELECT * FROM employee WHERE employee_id = %s"
        try:
            cursor.execute(sql, [employee_id])
            employee = cursor.fetchone()
            return employee
        except Exception as e:
            print(f"Error getting employee by ID: {e}")
            return None
        finally:
            cursor.close()
            conn.close()
    
    def update(self, employee_id, data):
        conn = self.get_db_connection()
        cursor = conn.cursor()
        sql = """
            UPDATE employee SET 
            first_name=%s, last_name=%s, position=%s, email=%s, phone=%s, department_id=%s
            WHERE employee_id = %s
        """
        try:
            params = (
                data.get('first_name'), data.get('last_name'), data.get('position'), 
                data.get('email'), data.get('phone'), data.get('department_id'), employee_id
            )
            cursor.execute(sql, params)
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Error updating employee: {e}")
            conn.rollback() 
            return False
        finally:
            cursor.close()
            conn.close()

    def delete(self, employee_id):
        conn = self.get_db_connection()
        cursor = conn.cursor()
        sql = "DELETE FROM employee WHERE employee_id = %s"
        try:
            cursor.execute(sql, [employee_id])
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Error deleting employee: {e}")
            conn.rollback()
            return False
        finally:
            cursor.close()
            conn.close()

    def get_employees_by_office(self, office_id):
        conn = self.get_db_connection()
        cursor = conn.cursor()
        sql = """
            SELECT 
                e.first_name, e.last_name, e.position, d.department_name, o.office_name, o.city
            FROM employee e
            JOIN department d ON e.department_id = d.department_id
            JOIN office o ON d.office_id = o.office_id
            WHERE o.office_id = %s
        """
        try:
            cursor.execute(sql, [office_id])
            employees = cursor.fetchall()
            return employees
        except Exception as e:
            print(f"Error executing M:1 query: {e}")
            return []
        finally:
            cursor.close()
            conn.close()

    def get_devices_by_workplace(self, workplace_id):
        conn = self.get_db_connection()
        cursor = conn.cursor()
        sql = """
            SELECT 
                d.brand, d.model, dt.type_name, wd.setup_date, w.desk_number
            FROM device d
            JOIN device_type dt ON d.device_type_id = dt.device_type_id
            JOIN workplace_device wd ON d.device_id = wd.device_id
            JOIN workplace w ON wd.workplace_id = w.workplace_id
            WHERE wd.workplace_id = %s
        """
        try:
            cursor.execute(sql, [workplace_id])
            devices = cursor.fetchall()
            return devices
        except Exception as e:
            print(f"Error executing M:M query: {e}")
            return []
        finally:
            cursor.close()
            conn.close()