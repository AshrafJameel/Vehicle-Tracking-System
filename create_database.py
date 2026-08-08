import sqlite3

conn = sqlite3.connect("vehicles.db")
cursor = conn.cursor()

# Drop table if it already exists
cursor.execute("DROP TABLE IF EXISTS vehicles")

# Create table
cursor.execute("""
CREATE TABLE vehicles(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    number TEXT UNIQUE,
    owner TEXT,
    model TEXT,
    manufacturer TEXT,
    phone TEXT,
    address TEXT,
    insurance TEXT,
    fuel TEXT,
    color TEXT,
    reg_date TEXT,
    rc_status TEXT
)
""")

# Sample data
vehicles = [

("AP21BC5853","Ashraf Jameel","Creta SX","Hyundai","9876543210","Guntur","Valid","Diesel","White","2023-05-12","Active"),

("TS09AB1234","Rahul Sharma","Swift VXI","Maruti Suzuki","9876500001","Hyderabad","Valid","Petrol","Red","2022-08-10","Active"),

("KA01MN4321","Priya Reddy","City ZX","Honda","9876500002","Bangalore","Expired","Petrol","Black","2021-03-15","Expired"),

("TN10CD7890","Arjun Kumar","Nexon","Tata","9876500003","Chennai","Valid","Diesel","Blue","2020-12-20","Active"),

("AP39XY5678","Sneha Rao","Baleno","Maruti Suzuki","9876500004","Vijayawada","Valid","Petrol","Silver","2023-01-18","Active")

]

cursor.executemany("""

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

""", vehicles)

conn.commit()
conn.close()

print("Database Created Successfully!")