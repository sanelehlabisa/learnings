# 🧾 Chapter 37: HAVING

**Definition:**
Filters grouped data (like `WHERE`, but for aggregates).

**Syntax:**
```sql
SELECT column, COUNT(*)
FROM table_name
GROUP BY column
HAVING COUNT(*) > 2;
```

**Example:**
```sql
SELECT grade, COUNT(*) AS student_count
FROM students
GROUP BY grade
HAVING COUNT(*) > 1;
```

Notes:
- Cannot use `WHERE` to filter aggregates — use `HAVING`.
- Works only after `GROUP BY`.