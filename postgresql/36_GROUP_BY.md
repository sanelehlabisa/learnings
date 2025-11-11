# 📊 Chapter 36: GROUP BY

**Definition:**
Groups rows that have the same values in specified columns. Often used with aggregate functions (`COUNT`, `SUM`, `AVG`, etc.).

**Syntax:**
```sql
SELECT column, COUNT(*)
FROM table_name
GROUP BY column;
```

**Example:**
```sql
SELECT grade, COUNT(*) AS student_count
FROM students
GROUP BY grade;
```

**Notes:**
- Aggregate functions must operate on grouped data.
- `GROUP BY` comes after `WHERE` but before `ORDER BY`.