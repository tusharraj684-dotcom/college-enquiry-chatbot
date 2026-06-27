import sqlite3

conn = sqlite3.connect("college.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS college_info(
    topic TEXT PRIMARY KEY,
    response TEXT
)
""")

data = [
    ("courses", "JECRC offers B.Tech programs in CSE, ECE, AIDS, CS-AI, EE, ME and Civil Engineering."),
    ("admission", "Admission is based on eligibility criteria and counselling process."),
    ("fees", "Please contact the admission office for the latest fee structure."),
    ("hostel", "Hostel facilities are available for boys and girls."),
    ("placement", "JECRC provides placement assistance and campus recruitment opportunities.")
]

cursor.executemany(
    "INSERT OR REPLACE INTO college_info VALUES (?,?)",
    data
)

conn.commit()

print("Database Created Successfully")

conn.close()