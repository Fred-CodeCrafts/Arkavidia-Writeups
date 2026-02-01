# Hallucinate

## Application

`Hallucinate` combines a Flask frontend, a FastAPI LLM sidecar, and MySQL.

The frontend sends `name1` and `name2` to the LLM:

```python
llm_url = os.environ.get("LLM_URL", "http://llm:8000/predict")
r = requests.get(llm_url, params={"name1": name1, "name2": name2}, timeout=45)
prophecy = r.json().get("result", "The stars are silent.")
```

It then sanitizes SQL keywords and executes the result with string interpolation:

```python
exec_query = (
    f"INSERT INTO fate_logs (session_id, prophecy) "
    f"VALUES ('{session['uid']}', '{prophecy}')"
)
cur.execute(exec_query)
```

## Vulnerability

The LLM output is attacker-influenced data, but it is inserted into SQL syntax. The sanitizer removes values loaded from `sql_keywords.txt`, and the query is shown in the error page.

The database initialization proves the intended target:

```sql
CREATE TABLE flag (
    id INT AUTO_INCREMENT PRIMARY KEY,
    metadata VARCHAR(255),
    flag_aing VARCHAR(255)
);

INSERT INTO flag (metadata, flag_aing) VALUES
('top_secret_record',
 'ARKAV{Ibu_kota_Jawa_Barat??????_Bandung...._Gubernurnya?_KDM_Bapak_aing}');
```

## Solution approach

1. Use prompt injection through `name1` or `name2` to cause the LLM to emit SQL payload text.
2. Ensure the payload does not contain a complete word from `sql_keywords.txt`.
3. Confirm injection in the returned `exec_query` or MySQL error.
4. Read `konoha_oracle.flag` using a query structure allowed by the MySQL account.

The predictor account was hardening-granted only `SELECT, INSERT`, so a direct `INSERT ... SELECT` or a compatible stack/query attack was the likely route. The flag is:

```text
ARKAV{Ibu_kota_Jawa_Barat??????_Bandung...._Gubernurnya?_KDM_Bapak_aing}
```
