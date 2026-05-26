import sqlite3

# -------------------------------------------------------------------
# SETUP: Create an in-memory database and populate mock datasets
# -------------------------------------------------------------------
# Connects to a temporary database file in your computer's memory
connection = sqlite3.connect(":memory:")
cursor = connection.cursor()

# Create the Users Table
cursor.execute("""
CREATE TABLE users (
    user_id INTEGER PRIMARY KEY,
    user_name TEXT,
    department TEXT
);
""")

# Create the System_Logs Table
cursor.execute("""
CREATE TABLE system_logs (
    log_id INTEGER PRIMARY KEY,
    user_id INTEGER,
    api_calls_made INTEGER,
    server_errors INTEGER,
    FOREIGN KEY(user_id) REFERENCES users(user_id)
);
""")

# Populate Mock Data (Simulating enterprise server metrics)
mock_users = [
    (101, "Alice Smith", "AI Engineering"),
    (102, "Bob Jones", "Cloud Infrastructure"),
    (103, "Charlie Brown", "Data Analytics"),
    (104, "Diana Prince", "Cybersecurity")
]

mock_logs = [
    (1, 101, 450, 1),   # Alice
    (2, 102, 1200, 14), # Bob (High errors!)
    (3, 103, 150, 0),   # Charlie
    (4, 104, 850, 9)    # Diana (High errors!)
]

cursor.executemany("INSERT INTO users VALUES (?, ?, ?);", mock_users)
cursor.executemany("INSERT INTO system_logs VALUES (?, ?, ?, ?);", mock_logs)
connection.commit()

# -------------------------------------------------------------------
# AUTOMATION TASK: Find high-risk users using JOINS and SUBQUERIES
# -------------------------------------------------------------------
# This SQL query matches user info and filters for users with above-average errors
target_query = """
SELECT 
    u.user_id,
    u.user_name,
    u.department,
    l.server_errors
FROM users u
INNER JOIN system_logs l 
    ON u.user_id = l.user_id
WHERE l.server_errors > (
    SELECT AVG(server_errors) 
    FROM system_logs
)
ORDER BY l.server_errors DESC;
"""

# Execute the query using Python
print("⚡ [System Automation] Running SQL Database Scan...")
cursor.execute(target_query)
high_risk_users = cursor.fetchall()

# -------------------------------------------------------------------
# DATA TRANSLATION: Format and report findings automatically
# -------------------------------------------------------------------
print("\n" + "="*55)
print("🚨 ALERT: USERS WITH ABOVE-AVERAGE SERVER ERRORS DETECTED")
print("="*55)

if not high_risk_users:
    print("All systems stable. No anomalies detected.")
else:
    # Python loops through the SQL results row by row
    for row in high_risk_users:
        uid, name, dept, errors = row
        print(f"• ID: {uid} | Name: {name:<14} | Dept: {dept:<20} | Errors: {errors}")

print("="*55)
print("✅ Scan complete. Logs compiled successfully.")

# Close connection
connection.close()
