from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# DB Connection
db = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="1234",
    database="employee_db"
)

cursor = db.cursor()

# Home - Display Employees
@app.route('/')
def index():
    cursor.execute("SELECT * FROM employees")
    data = cursor.fetchall()
    return render_template('index.html', employees=data)

# Add Employee
@app.route('/add', methods=['POST'])
def add_employee():
    name = request.form['name']
    email = request.form['email']
    role = request.form['role']
    salary = request.form['salary']

    query = "INSERT INTO employees (name, email, role, salary) VALUES (%s, %s, %s, %s)"
    values = (name, email, role, salary)

    cursor.execute(query, values)
    db.commit()

    return redirect('/')

# Delete Employee
@app.route('/delete/<int:id>')
def delete_employee(id):
    cursor.execute("DELETE FROM employees WHERE id=%s", (id,))
    db.commit()
    return redirect('/')

# Update Employee Page
@app.route('/edit/<int:id>')
def edit_employee(id):
    cursor.execute("SELECT * FROM employees WHERE id=%s", (id,))
    employee = cursor.fetchone()
    return render_template('edit.html', emp=employee)

# Update Employee Logic
@app.route('/update/<int:id>', methods=['POST'])
def update_employee(id):
    name = request.form['name']
    email = request.form['email']
    role = request.form['role']
    salary = request.form['salary']

    query = "UPDATE employees SET name=%s, email=%s, role=%s, salary=%s WHERE id=%s"
    values = (name, email, role, salary, id)

    cursor.execute(query, values)
    db.commit()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)