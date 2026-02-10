from app import app
from app import Employee
from flask import render_template

with app.app_context():
    employees = Employee.query.limit(5).all()
    output = render_template('index.html', allemployees=employees)
    print(output[:1000])
