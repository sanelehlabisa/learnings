# 🔗 Chapter 35: UNION

**Definition:**
Combines results from multiple `SELECT` statements.
Removes duplicates by default.

**Syntax:**
```sql
SELECT column FROM tableA
UNION
SELECT column FROM tableB;
```

**Example:**
```sql
SELECT name FROM students
UNION
SELECT name FROM teachers;
```

Notes:
- `UNION ALL` keeps duplicates.
- All queries must have same number & type of columns.
- Good for merging similar datasets.