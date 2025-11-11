# 🎯 Chapter 20 — LIMIT

**Syntax**
```sql
SELECT * FROM table_name
LIMIT number;
```

**Example**
```sql
SELECT * FROM students
LIMIT 5;
```

**Notes**
- Returns only the first `n` rows.
- Combine with `ORDER BY` to get top/bottom rows:
```sql
SELECT * FROM students
ORDER BY age DESC
LIMIT 3;
```