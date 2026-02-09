from flask import Blueprint, request, jsonify
from Database.models import Employee
from Database.database import SessionLocal

employee_bp = Blueprint("employee", __name__, url_prefix="/employee")


# ----------- POST : Add Employee -----------

@employee_bp.route("/add", methods=["POST"])
def add_employee():

    data = request.json

    with SessionLocal() as session:

        existing = session.query(Employee).filter_by(emp_id=data["emp_id"]).first()

        if existing:
            return jsonify({"error": "Employee already exists"}), 400

        emp = Employee(
            emp_id=data["emp_id"],
            emp_salary=data["emp_salary"],
            emp_annual_salary=data["emp_annual_salary"],
            emp_pf=data["emp_pf"]
        )

        session.add(emp)
        session.commit()

        return jsonify({"message": "Employee added successfully"})


# ----------- GET : View All Employees -----------

@employee_bp.route("/all", methods=["GET"])
def get_all():

    with SessionLocal() as session:

        employees = session.query(Employee).all()

        result = []

        for e in employees:
            result.append({
                "emp_id": e.emp_id,
                "emp_salary": e.emp_salary,
                "emp_annual_salary": e.emp_annual_salary,
                "emp_pf": e.emp_pf
            })

        return jsonify(result)


# ----------- PUT : Update Employee -----------

@employee_bp.route("/update/<emp_id>", methods=["PUT"])
def update_employee(emp_id):

    data = request.json

    with SessionLocal() as session:

        emp = session.query(Employee).filter_by(emp_id=emp_id).first()

        if not emp:
            return jsonify({"error": "Employee not found"}), 404

        emp.emp_salary = data.get("emp_salary", emp.emp_salary)
        emp.emp_annual_salary = data.get("emp_annual_salary", emp.emp_annual_salary)
        emp.emp_pf = data.get("emp_pf", emp.emp_pf)

        session.commit()

        return jsonify({"message": "Employee updated successfully"})


# ----------- DELETE : Delete Employee -----------

@employee_bp.route("/delete/<emp_id>", methods=["DELETE"])
def delete_employee(emp_id):

    with SessionLocal() as session:

        emp = session.query(Employee).filter_by(emp_id=emp_id).first()

        if not emp:
            return jsonify({"error": "Employee not found"}), 404

        session.delete(emp)
        session.commit()

        return jsonify({"message": "Employee deleted successfully"})
