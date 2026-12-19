import sqlite3
def create_database():
    conn = sqlite3.connect("company.db")
    cursor = conn.cursor()
    cursor.execute("""
                    CREATE TABLE IF NOT EXISTS employees(
                    emp id INTEGER PRIMARY KEY,
                    name TEXT,
                    department TEXT,
                    salary INTEGER,
                    city TEXT
                    )
                    """)

    cursor.execute("SELECT COUNT(*) FROM employees")
    if cursor.fetchone()[0] == 0:
        employees = [
            (1,"ramesh","IT",35000,"Nellore"),
            (2,"rakesh","HR",25000,"Chennai"),
            (3,"rajesh","IT",45000,"Banglore"),
            (4,"mahesh","SALES",30000,"Hyderabad"),
            (5,"sai","HR",28000,"Nellore"),
        ]

        cursor.executemany(
            "INSERT INTO employees VALUES(?,?,?,?,?)",employees
        )

    conn.commit()
    conn.close()