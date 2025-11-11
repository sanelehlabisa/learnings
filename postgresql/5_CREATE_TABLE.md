# 🧩 Chapter 5 — CREATE TABLE

**Syntax**
```sql
CREATE TABLE table_name (
    column1 datatype,
    column2 datatype,
    column3 datatype,
    ...
);
```

**Example**
```sql
CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50),
    age INT,
    grade CHAR(2)
);
```

**Notes**
- `SERIAL` auto-increments.
- Always set a **PRIMARY KEY**.
- Use correct **data types** (INT, VARCHAR, DATE, BOOLEAN, etc.).