# ➕ Chapter 23 — SUM

**Syntax**
```sql
SELECT SUM(column_name) FROM table_name;
```

**Example**
```sql
SELECT SUM(age) AS TotalAge FROM students;
```

**Notes**
- Only works with numeric columns.
- Can combine with `WHERE` to sum specific rows.