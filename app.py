
import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)


# Database Connection
def get_db_connection():
    conn = sqlite3.connect("database.db", timeout=30)
    conn.execute("PRAGMA busy_timeout = 30000")
    return conn


# Create Student Table
def create_table():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll_number TEXT UNIQUE NOT NULL,
            department TEXT NOT NULL,
            phone TEXT
        )
    """)
    conn.commit()
    conn.close()


# Create Bus Table
def create_bus_table():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS buses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            bus_number TEXT UNIQUE NOT NULL,
            bus_name TEXT NOT NULL,
            capacity INTEGER NOT NULL,
            driver_name TEXT NOT NULL,
            driver_phone TEXT
        )
    """)
    conn.commit()
    conn.close()


# Create Route Table
def create_route_table():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS routes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            route_name TEXT NOT NULL,
            starting_point TEXT NOT NULL,
            destination TEXT NOT NULL,
            stops TEXT
        )
    """)
    conn.commit()
    conn.close()


# Create Driver Table
def create_driver_table():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS drivers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            driver_name TEXT NOT NULL,
            license_number TEXT UNIQUE NOT NULL,
            phone TEXT NOT NULL,
            experience INTEGER
        )
    """)
    conn.commit()
    conn.close()


# Create All Tables
create_table()
create_bus_table()
create_route_table()
create_driver_table()


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Admin Dashboard
@app.route("/admin")
def admin():
    return render_template("admin.html")


# ---------------- STUDENT MANAGEMENT ----------------

@app.route("/students", methods=["GET", "POST"])
def students():

    conn = get_db_connection()

    if request.method == "POST":
        name = request.form["name"]
        roll = request.form["roll_number"]
        department = request.form["department"]
        phone = request.form["phone"]

        conn.execute("""
            INSERT INTO students
            (name, roll_number, department, phone)
            VALUES (?, ?, ?, ?)
        """, (name, roll, department, phone))

        conn.commit()
        conn.close()
        return redirect("/students")

    student_list = conn.execute(
        "SELECT * FROM students"
    ).fetchall()

    conn.close()
    return render_template("students.html", students=student_list)


@app.route("/edit_student/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):

    conn = get_db_connection()

    if request.method == "POST":
        name = request.form["name"]
        roll = request.form["roll_number"]
        department = request.form["department"]
        phone = request.form["phone"]

        conn.execute("""
            UPDATE students
            SET name = ?, roll_number = ?, department = ?, phone = ?
            WHERE id = ?
        """, (name, roll, department, phone, student_id))

        conn.commit()
        conn.close()
        return redirect("/students")

    student = conn.execute(
        "SELECT * FROM students WHERE id = ?", (student_id,)
    ).fetchone()

    conn.close()
    return render_template("edit_student.html", student=student)


@app.route("/delete_student/<int:student_id>", methods=["POST"])
def delete_student(student_id):

    conn = get_db_connection()
    conn.execute(
        "DELETE FROM students WHERE id = ?", (student_id,)
    )
    conn.commit()
    conn.close()

    return redirect("/students")


# ---------------- BUS MANAGEMENT ----------------

@app.route("/buses", methods=["GET", "POST"])
def buses():

    conn = get_db_connection()

    if request.method == "POST":
        bus_number = request.form["bus_number"]
        bus_name = request.form["bus_name"]
        capacity = request.form["capacity"]
        driver_name = request.form["driver_name"]
        driver_phone = request.form["driver_phone"]

        conn.execute("""
            INSERT INTO buses
            (bus_number, bus_name, capacity, driver_name, driver_phone)
            VALUES (?, ?, ?, ?, ?)
        """, (bus_number, bus_name, capacity, driver_name, driver_phone))

        conn.commit()
        conn.close()
        return redirect("/buses")

    bus_list = conn.execute(
        "SELECT * FROM buses"
    ).fetchall()

    conn.close()
    return render_template("buses.html", buses=bus_list)


@app.route("/edit_bus/<int:bus_id>", methods=["GET", "POST"])
def edit_bus(bus_id):

    conn = get_db_connection()

    if request.method == "POST":
        bus_number = request.form["bus_number"]
        bus_name = request.form["bus_name"]
        capacity = request.form["capacity"]
        driver_name = request.form["driver_name"]
        driver_phone = request.form["driver_phone"]

        conn.execute("""
            UPDATE buses
            SET bus_number = ?, bus_name = ?, capacity = ?,
                driver_name = ?, driver_phone = ?
            WHERE id = ?
        """, (bus_number, bus_name, capacity,
              driver_name, driver_phone, bus_id))

        conn.commit()
        conn.close()
        return redirect("/buses")

    bus = conn.execute(
        "SELECT * FROM buses WHERE id = ?", (bus_id,)
    ).fetchone()

    conn.close()
    return render_template("edit_bus.html", bus=bus)


@app.route("/delete_bus/<int:bus_id>", methods=["POST"])
def delete_bus(bus_id):

    conn = get_db_connection()
    conn.execute(
        "DELETE FROM buses WHERE id = ?", (bus_id,)
    )
    conn.commit()
    conn.close()

    return redirect("/buses")


# ---------------- ROUTE MANAGEMENT ----------------

@app.route("/routes", methods=["GET", "POST"])
def routes():

    conn = get_db_connection()

    if request.method == "POST":
        route_name = request.form["route_name"]
        starting_point = request.form["starting_point"]
        destination = request.form["destination"]
        stops = request.form["stops"]

        conn.execute("""
            INSERT INTO routes
            (route_name, starting_point, destination, stops)
            VALUES (?, ?, ?, ?)
        """, (route_name, starting_point, destination, stops))

        conn.commit()
        conn.close()
        return redirect("/routes")

    route_list = conn.execute(
        "SELECT * FROM routes"
    ).fetchall()

    conn.close()
    return render_template("routes.html", routes=route_list)


@app.route("/edit_route/<int:route_id>", methods=["GET", "POST"])
def edit_route(route_id):

    conn = get_db_connection()

    if request.method == "POST":
        route_name = request.form["route_name"]
        starting_point = request.form["starting_point"]
        destination = request.form["destination"]
        stops = request.form["stops"]

        conn.execute("""
            UPDATE routes
            SET route_name = ?, starting_point = ?,
                destination = ?, stops = ?
            WHERE id = ?
        """, (route_name, starting_point, destination, stops, route_id))

        conn.commit()
        conn.close()
        return redirect("/routes")

    route = conn.execute(
        "SELECT * FROM routes WHERE id = ?", (route_id,)
    ).fetchone()

    conn.close()
    return render_template("edit_route.html", route=route)


@app.route("/delete_route/<int:route_id>", methods=["POST"])
def delete_route(route_id):

    conn = get_db_connection()
    conn.execute(
        "DELETE FROM routes WHERE id = ?", (route_id,)
    )
    conn.commit()
    conn.close()

    return redirect("/routes")


# ---------------- DRIVER MANAGEMENT ----------------

@app.route("/drivers", methods=["GET", "POST"])
def drivers():

    conn = get_db_connection()

    if request.method == "POST":
        driver_name = request.form["driver_name"]
        license_number = request.form["license_number"]
        phone = request.form["phone"]
        experience = request.form["experience"]

        conn.execute("""
            INSERT INTO drivers
            (driver_name, license_number, phone, experience)
            VALUES (?, ?, ?, ?)
        """, (driver_name, license_number, phone, experience))

        conn.commit()
        conn.close()
        return redirect("/drivers")

    driver_list = conn.execute(
        "SELECT * FROM drivers"
    ).fetchall()

    conn.close()
    return render_template("drivers.html", drivers=driver_list)


@app.route("/edit_driver/<int:driver_id>", methods=["GET", "POST"])
def edit_driver(driver_id):

    conn = get_db_connection()

    if request.method == "POST":
        driver_name = request.form["driver_name"]
        license_number = request.form["license_number"]
        phone = request.form["phone"]
        experience = request.form["experience"]

        conn.execute("""
            UPDATE drivers
            SET driver_name = ?, license_number = ?,
                phone = ?, experience = ?
            WHERE id = ?
        """, (driver_name, license_number, phone,
              experience, driver_id))

        conn.commit()
        conn.close()
        return redirect("/drivers")

    driver = conn.execute(
        "SELECT * FROM drivers WHERE id = ?", (driver_id,)
    ).fetchone()

    conn.close()
    return render_template("edit_driver.html", driver=driver)


@app.route("/delete_driver/<int:driver_id>", methods=["POST"])
def delete_driver(driver_id):

    conn = get_db_connection()
    conn.execute(
        "DELETE FROM drivers WHERE id = ?", (driver_id,)
    )
    conn.commit()
    conn.close()

    return redirect("/drivers")


# Run Flask Application
if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
