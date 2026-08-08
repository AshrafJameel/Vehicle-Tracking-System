from flask import Flask, render_template, request, redirect
from database import (
    get_vehicle,
    get_vehicle_by_id,
    get_all_vehicles,
    search_vehicle,
    add_vehicle,
    update_vehicle,
    delete_vehicle,
    get_dashboard_stats
)
from detect_plate import detect_number
import os

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


# ---------------- HOME ----------------

@app.route("/")
def home():
    return render_template("index.html")


# ---------------- SEARCH VEHICLE ----------------

@app.route("/search", methods=["POST"])
def search():

    vehicle_number = request.form.get("number", "").strip()

    image = request.files.get("image")

    if image and image.filename != "":

        image_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            image.filename
        )

        image.save(image_path)

        detected = detect_number(image_path)

        if detected:
            vehicle_number = detected

    vehicle_number = vehicle_number.upper().replace(" ", "")

    vehicle = get_vehicle(vehicle_number)

    return render_template(
        "result.html",
        vehicle=vehicle,
        number=vehicle_number
    )


# ---------------- ADMIN LOGIN ----------------

@app.route("/login")
def login():
    return render_template("admin_login.html")


@app.route("/admin", methods=["POST"])
def admin():

    username = request.form["username"]
    password = request.form["password"]

    if username == "admin" and password == "admin123":
        return redirect("/admin_dashboard")

    return "<h2>Invalid Username or Password</h2>"


# ---------------- ADMIN DASHBOARD ----------------

@app.route("/admin_dashboard")
def admin_dashboard():

    vehicles = get_all_vehicles()

    total, active, expired, insurance = get_dashboard_stats()

    return render_template(
        "admin_dashboard.html",
        vehicles=vehicles,
        total=total,
        active=active,
        expired=expired,
        insurance=insurance
    )


# ---------------- VIEW VEHICLES ----------------

@app.route("/view")
def view():

    vehicles = get_all_vehicles()

    return render_template(
        "view_vehicles.html",
        vehicles=vehicles
    )


# ---------------- ADMIN SEARCH ----------------

@app.route("/admin_search", methods=["POST"])
def admin_search():

    keyword = request.form["keyword"]

    vehicles = search_vehicle(keyword)

    return render_template(
        "view_vehicles.html",
        vehicles=vehicles
    )


# ---------------- ADD VEHICLE ----------------

@app.route("/add")
def add():
    return render_template("add_vehicle.html")


@app.route("/save", methods=["POST"])
def save():

    data = (

        request.form["number"],
        request.form["owner"],
        request.form["model"],
        request.form["manufacturer"],
        request.form["phone"],
        request.form["address"],
        request.form["insurance"],
        request.form["fuel"],
        request.form["color"],
        request.form["reg_date"],
        request.form["rc_status"]

    )

    add_vehicle(data)

    return redirect("/view")


# ---------------- EDIT VEHICLE ----------------

@app.route("/edit/<int:id>")
def edit(id):

    vehicle = get_vehicle_by_id(id)

    return render_template(
        "edit_vehicle.html",
        vehicle=vehicle
    )


# ---------------- UPDATE VEHICLE ----------------

@app.route("/update", methods=["POST"])
def update():

    data = (

        request.form["number"],
        request.form["owner"],
        request.form["model"],
        request.form["manufacturer"],
        request.form["phone"],
        request.form["address"],
        request.form["insurance"],
        request.form["fuel"],
        request.form["color"],
        request.form["reg_date"],
        request.form["rc_status"],
        request.form["id"]

    )

    update_vehicle(data)

    return redirect("/view")


# ---------------- DELETE VEHICLE ----------------

@app.route("/delete/<int:id>")
def delete(id):

    delete_vehicle(id)

    return redirect("/view")


# ---------------- RUN ----------------

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )