import sqlite3

DB_NAME = "vehicles.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


# ---------------- GET VEHICLE BY NUMBER ----------------

def get_vehicle(vehicle_number):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM vehicles WHERE number=?",
        (vehicle_number,)
    )

    vehicle = cursor.fetchone()

    conn.close()

    return vehicle


# ---------------- GET VEHICLE BY ID ----------------

def get_vehicle_by_id(vehicle_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM vehicles WHERE id=?",
        (vehicle_id,)
    )

    vehicle = cursor.fetchone()

    conn.close()

    return vehicle


# ---------------- GET ALL VEHICLES ----------------

def get_all_vehicles():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM vehicles ORDER BY id DESC"
    )

    vehicles = cursor.fetchall()

    conn.close()

    return vehicles


# ---------------- SEARCH VEHICLE ----------------

def search_vehicle(keyword):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM vehicles
        WHERE number LIKE ?
           OR owner LIKE ?
        ORDER BY id DESC
        """,
        (
            "%" + keyword + "%",
            "%" + keyword + "%"
        )
    )

    vehicles = cursor.fetchall()

    conn.close()

    return vehicles


# ---------------- ADD VEHICLE ----------------

def add_vehicle(data):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO vehicles(
            number,
            owner,
            model,
            manufacturer,
            phone,
            address,
            insurance,
            fuel,
            color,
            reg_date,
            rc_status
        )

        VALUES(?,?,?,?,?,?,?,?,?,?,?)
        """,
        data
    )

    conn.commit()
    conn.close()


# ---------------- UPDATE VEHICLE ----------------

def update_vehicle(data):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE vehicles

        SET

        number=?,
        owner=?,
        model=?,
        manufacturer=?,
        phone=?,
        address=?,
        insurance=?,
        fuel=?,
        color=?,
        reg_date=?,
        rc_status=?

        WHERE id=?
        """,
        data
    )

    conn.commit()
    conn.close()


# ---------------- DELETE VEHICLE ----------------

def delete_vehicle(vehicle_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM vehicles WHERE id=?",
        (vehicle_id,)
    )

    conn.commit()
    conn.close()


# ---------------- DASHBOARD STATS ----------------

def get_dashboard_stats():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM vehicles")
    total = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM vehicles WHERE rc_status='Active'"
    )
    active = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM vehicles WHERE rc_status='Expired'"
    )
    expired = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM vehicles WHERE insurance='Valid'"
    )
    insurance = cursor.fetchone()[0]

    conn.close()

    return total, active, expired, insurance