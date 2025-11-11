# 🧠 Chapter 41: CASE

**Definition:**
Lets you perform conditional logic in SQL (like `if / else`).

**Syntax:**
```sql
CASE
    WHEN condition THEN result
    [WHEN condition THEN result ...]
    [ELSE result]
END
```

**Example:**
```sql
SELECT name,
CASE
    WHEN grade = 'A' THEN 'Excellent'
    WHEN grade = 'B' THEN 'Good'
    ELSE 'Needs Improvement'
END AS performance
FROM students;
```

**Notes:**
- Evaluates conditions in order.
- Returns first match only.
- Works in `SELECT`, `ORDER BY`, and `WHERE`.