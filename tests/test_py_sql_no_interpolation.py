from helpers import FIXTURES, assert_flagged, flagged

RULE = "PY-SQL-NO-INTERPOLATION"


def test_sql_flags_every_interpolation():
    assert_flagged(
        FIXTURES / "sql_bad.py",
        RULE,
        [
            'cursor.execute(f"SELECT id FROM t WHERE id = {user_id}")',
            'cursor.execute("SELECT id FROM t WHERE id = %s" % (user_id,))',
            'cursor.execute("SELECT {}".format(user_id))',
            'cursor.execute("SELECT " + str(user_id))',
            "cursor.execute(template % user_id)",
            "cursor.execute(template.format(user_id))",
            'cursor.executemany(f"INSERT INTO t VALUES ({user_id})", [])',
            'qs.raw(f"SELECT {user_id}")',
            'RawSQL("SELECT %s" % (user_id,), [])',
            'qs.extra(where=[f"id = {user_id}"], select={"label": "name + " + user_id})',
        ],
    )
    sample = flagged(FIXTURES / "sql_bad.py", RULE)[0]
    assert "placeholders" in sample.message


def test_sql_params_are_clean():
    assert flagged(FIXTURES / "sql_good.py", RULE) == []
