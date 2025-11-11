# 📂 Chapter 14 — Create Demo Database

**Create Database**
```sql
CREATE DATABASE school;
```

**Connect to Database**
```bash
\c school
```

**Create Tables for Demo**
```sql
CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50),
    age INT,
    grade CHAR(2)
);

CREATE TABLE teachers (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50),
    subject VARCHAR(50)
);
```

**Notes**
- Always set **PRIMARY KEY** for unique identification.
- Useful for testing queries without affecting production data.