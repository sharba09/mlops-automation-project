# ⚡ MLOps Automation: System Log Reporting Pipeline

An automated data infrastructure utility designed to parse simulated enterprise server metrics, isolate system performance anomalies, and compile high-risk operational reports.

## 🛠️ Tech Stack & Concepts Demonstrated
*   **Language:** Python 3.x (Standard Library Ecosystem)
*   **Database Engine:** SQLite (In-Memory Architecture)
*   **SQL Logic:** Advanced Relational Joins (`INNER JOIN`) & Nested Queries (`SUBQUERIES`)
*   **Automation:** Scripted programmatic extraction and terminal report translation

## 🔍 How the Data Pipeline Operates

The pipeline simulates a corporate database environment (similar to PeopleSoft architecture) by linking user records to live infrastructure performance metrics. 

### 1. Relational Matching (The Explicit Join)
The system hooks data horizontally by matching unique identifiers across separate datasets to form a unified baseline row:
```sql
FROM users u
INNER JOIN system_logs l ON u.user_id = l.user_id
```

### 2. Anomaly Isolation (The Subquery)
The system calculates a dynamic baseline global average of server errors using an inner subquery. The outer query then filters out only the users who exceed that threshold:
```sql
WHERE l.server_errors > (SELECT AVG(server_errors) FROM system_logs)
```

## 🚀 Execution & Sample Output

When executed via a terminal or runtime environment, the Python automation script runs the isolated query layout and constructs a formatted operational alert:

```text
=======================================================
🚨 ALERT: USERS WITH ABOVE-AVERAGE SERVER ERRORS DETECTED
=======================================================
• ID: 102 | Name: Bob Jones      | Dept: Cloud Infrastructure | Errors: 14
• ID: 104 | Name: Diana Prince   | Dept: Cybersecurity        | Errors: 9
=======================================================
```
