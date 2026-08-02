import sqlite3


def create_connection():
    connection = sqlite3.connect("quality.db")
    return connection


def create_tables():
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS aircraft (
        aircraft_id INTEGER PRIMARY KEY AUTOINCREMENT,
        model TEXT NOT NULL,
        line_number INTEGER NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS nonconformances (
        nc_id INTEGER PRIMARY KEY AUTOINCREMENT,
        aircraft_id INTEGER NOT NULL,
        defect_type TEXT NOT NULL,
        severity TEXT NOT NULL,
        area TEXT NOT NULL,
        date_found TEXT NOT NULL,
        status TEXT NOT NULL,
        FOREIGN KEY (aircraft_id) REFERENCES aircraft(aircraft_id)
    )
    """)

    connection.commit()
    connection.close()

def insert_sample_data():
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO aircraft (model, line_number)
        VALUES (?, ?)
    """, ("787", 1124))

    aircraft_1124_id = cursor.lastrowid

    cursor.execute("""
        INSERT INTO aircraft (model, line_number)
        VALUES (?, ?)
    """, ("787", 1125))

    aircraft_1125_id = cursor.lastrowid

    cursor.execute("""
        INSERT INTO nonconformances
        (
            aircraft_id,
            defect_type,
            severity,
            area,
            date_found,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        aircraft_1124_id,
        "Tool Mark",
        "High",
        "Section 47",
        "2026-06-18",
        "Open",
    ))

    cursor.execute("""
        INSERT INTO nonconformances
        (
            aircraft_id,
            defect_type,
            severity,
            area,
            date_found,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        aircraft_1124_id,
        "Gap Out Of Tolerance",
        "Medium",
        "Section 48",
        "2026-06-18",
        "Open",
    ))

    cursor.execute("""
        INSERT INTO nonconformances
        (
            aircraft_id,
            defect_type,
            severity,
            area,
            date_found,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        aircraft_1125_id,
        "Missing Fastener",
        "High",
        "Section 11",
        "2026-06-18",
        "Closed",
    ))

    connection.commit()
    connection.close()

def view_aircraft():
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM aircraft")

    rows = cursor.fetchall()

    for row in rows:
        print(row)

    connection.close()

def view_nonconformances():

    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM nonconformances")

    rows = cursor.fetchall()

    for row in rows:
        print(row)

    connection.close()

def view_high_severity_defects():

    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT *
    FROM nonconformances
    WHERE severity = 'High'
    """)                   

    rows = cursor.fetchall()

    for row in rows:
        print(row)

    connection.close()

def count_closed_defects():
    
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT COUNT(*)
    FROM nonconformances
    WHERE status = 'Closed'
    """)

    rows = cursor.fetchall()

    for row in rows:
        print(row)

    connection.close()

def view_defects_with_aircraft_info():
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT
        aircraft.model,
        aircraft.line_number,
         nonconformances.defect_type,
         nonconformances.severity,
         nonconformances.area,
        nonconformances.status
    FROM nonconformances
    JOIN aircraft
    ON nonconformances.aircraft_id = aircraft.aircraft_id
    """)

    rows = cursor.fetchall()

    for row in rows:
        print(row) 

    connection.close()

def count_defects_by_type():
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT defect_type, COUNT(*)
    FROM nonconformances
    GROUP BY defect_type
    """)

    rows = cursor.fetchall()

    for row in rows:
        print(row)

    connection.close()

def count_high_severity_by_aircraft():
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT 
        aircraft.line_number,
        COUNT(*)
    FROM nonconformances
    JOIN aircraft
    ON nonconformances.aircraft_id = aircraft.aircraft_id
    WHERE nonconformances.severity = 'High'
    GROUP BY aircraft.line_number
    """)

    rows = cursor.fetchall()

    for row in rows:
        print(row)

    connection.close()

def count_open_defects_by_aircraft():
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT 
        aircraft.line_number,
        COUNT(*)
    FROM nonconformances
    JOIN aircraft
    ON nonconformances.aircraft_id = aircraft.aircraft_id
    WHERE nonconformances.status = 'Open'
    GROUP BY aircraft.line_number
    """)

    rows = cursor.fetchall()

    for row in rows:
        print(row)

    connection.close()

def count_medium_defects_by_aircraft():
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT aircraft.line_number,
            COUNT(*)
    FROM nonconformances
    JOIN aircraft
    ON nonconformances.aircraft_id = aircraft.aircraft_id
    WHERE nonconformances.severity = 'Medium'
    GROUP BY aircraft.line_number               
""")
    
    rows = cursor.fetchall()

    for row in rows:
        print(row)

    connection.close()

def count_open_defects_by_type():
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT defect_type, COUNT(*)
    FROM nonconformances
    WHERE status = 'Open'
    GROUP BY defect_type               
""")
    
    rows = cursor.fetchall()

    for row in rows:
        print(row)

    connection.close()
    
def get_aircraft():
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT aircraft_id, model, line_number
        FROM aircraft
        ORDER BY line_number
    """)

    rows = cursor.fetchall()
    connection.close()
    return rows


def add_nonconformance(
    aircraft_id,
    defect_type,
    severity,
    area,
    date_found,
    status
):
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO nonconformances
        (
            aircraft_id,
            defect_type,
            severity,
            area,
            date_found,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        aircraft_id,
        defect_type,
        severity,
        area,
        date_found,
        status
    ))

    connection.commit()
    new_nc_id = cursor.lastrowid
    connection.close()

    return new_nc_id

def reset_database():

    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("DELETE FROM nonconformances")
    cursor.execute("DELETE FROM aircraft")

    connection.commit()
    connection.close()

    print("Database reset successfully.")

def setup_test_data():

    reset_database()
    insert_sample_data()

if __name__ == "__main__":
    create_tables()
    print("Database and tables created successfully.")

    