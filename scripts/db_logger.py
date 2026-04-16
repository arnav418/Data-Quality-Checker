import pymysql

def log_issues(issues):
    conn = pymysql.connect(
        host="127.0.0.1",
        user="root",
        password="arnav123",
        database="data_quality_db",
        port=3306
    )

    cursor = conn.cursor()

    for issue in issues:
        cursor.execute(
            "INSERT INTO audit_log (issue) VALUES (%s)",
            (issue,)
        )

    conn.commit()
    conn.close()

    print("✅ Issues logged to database!")