# Hallucinate

## Challenge surface

The challenge uses a Flask web service and a separate FastAPI/LLM service. The web service accepts `name1` and `name2`, sends them to the LLM service, receives a sentence, removes configured SQL keywords from it, and then interpolates the result into SQL.

## Vulnerability

The insertion is not parameterized:

```python
exec_query = (
    "INSERT INTO fate_logs (session_id, prophecy) "
    f"VALUES ('{session['uid']}', '{prophecy}')"
)
```

The application also returns the generated query and database error details in the result page.

## Exploitation idea

1. Use the LLM prompt boundary to produce a string containing the required SQL syntax.
2. Bypass the output sanitizer by avoiding or obfuscating entries in `sql_keywords.txt`.
3. Confirm injection by distinguishing normal response content from database errors or additional returned rows.
4. Use stacked or UNION-style behavior only if the database connection and query context permit it.

The installed database is MySQL. The `SELECT` is session-filtered, so successful extraction should focus on values readable by the current session or on a file-reading function only if enabled by the MySQL account.
