# 🔹 Chapter 40: ALL

**Definition:**
Compares a value to all values in a list or subquery.

**Syntax:**
```sql
SELECT column
FROM table_name
WHERE column >= ALL (subquery);
```

**Example:**
```sql
SELECT name
FROM students
WHERE age >= ALL (SELECT age FROM students WHERE grade = 'A');
```

**Notes:**
- Returns `TRUE` only if the condition is true for every value.
- Opposite of `ANY`.