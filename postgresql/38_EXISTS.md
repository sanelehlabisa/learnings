# ✅ Chapter 38: EXISTS

**Definition:**
Checks if a subquery returns any rows. Returns `TRUE` or `FALSE`.

**Syntax:**
```sql
SELECT column
FROM table_name
WHERE EXISTS (subquery);
```

**Example:**
```sql
SELECT name
FROM students
WHERE EXISTS (SELECT 1 FROM teachers WHERE teachers.id = students.teacher_id);
```

Notes:
- Often used for **conditional filtering** based on another table.
- Returns rows only if subquery yields results.