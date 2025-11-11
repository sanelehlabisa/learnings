# 🧭 Chapter 27 — BETWEEN

**Syntax**
```sql
SELECT * FROM table_name
WHERE column_name BETWEEN value1 AND value2;
```

**Example**
```sql
SELECT * FROM students
WHERE age BETWEEN 18 AND 22;
```

**Notes**
- Works for numbers, dates, and text (alphabetical).
- Use `NOT BETWEEN` to exclude the range.