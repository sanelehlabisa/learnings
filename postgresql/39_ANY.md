# ⚡ Chapter 39: ANY

**Definition:**
Compares a value to any value in a list or subquery.

**Syntax:**
```sql
SELECT column
FROM table_name
WHERE column > ANY (subquery);
```

**Example:**
```sql
SELECT name
FROM students
WHERE age > ANY (SELECT age FROM students WHERE grade = 'A');
```

**Notes:**
- Use with operators like `=`, `>`, `<`.
- Returns `TRUE` if the condition matches **any value** in the list.