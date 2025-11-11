# 📉 Chapter 21 — MIN and MAX

**Syntax**
```sql
SELECT MIN(column_name) FROM table_name;
SELECT MAX(column_name) FROM table_name;
```

**Example**
```sql
SELECT MIN(age) AS Youngest FROM students;
SELECT MAX(age) AS Oldest FROM students;
```

**Notes**
- Can be combined with `WHERE` to filter before aggregation.
- Returns a single value.