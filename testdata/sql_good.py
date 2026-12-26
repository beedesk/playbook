def good(cursor, user_id, qs, RawSQL, template):
    statement = f"SELECT {user_id}"
    cursor.execute(statement)
    cursor.execute("SELECT id FROM t WHERE id = %s", [user_id])
    cursor.executemany("INSERT INTO t VALUES (%s)", [[user_id]])
    qs.raw("SELECT id FROM t WHERE id = %s", [user_id])
    RawSQL("SELECT id FROM t WHERE id = %s", [user_id])
    qs.extra(where=["id = %s"], select={"label": "a + b"}, params=[user_id])
    cursor.execute("SELECT 1")
    cursor.execute(lambda: user_id + 1)
