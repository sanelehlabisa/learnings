# 📊 Chapter 19 — ORDER BY

**Syntax**
```sql
SELECT * FROM table_name
ORDER BY column1 [ASC|DESC], column2 [ASC|DESC];
```

**Examples**
```sql
SELECT * FROM students
ORDER BY age ASC;

SELECT * FROM students
ORDER BY grade DESC, name ASC;
```

**Notes**
- Default order is `ASC` (ascending).
- Useful for sorting query results for readability or reporting.