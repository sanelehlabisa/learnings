# 🔎 Chapter 18 — WHERE

**Syntax**
```sql
SELECT * FROM table_name
WHERE condition;
```

**Examples**
```sql
SELECT * FROM students
WHERE age >= 18;

SELECT * FROM students
WHERE grade = 'A';
```

**Notes**
- Supports comparison (`=`, `>`, `<`, `>=`, `<=`, `<>`)
- Supports logical operators (`AND`, `OR`, `NOT`)
- Works with `LIKE`, `IN`, `BETWEEN` for flexible filtering.