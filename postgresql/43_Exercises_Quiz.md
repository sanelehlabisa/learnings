# 🧩 Chapter 43: PostgreSQL Exercises / Quiz

**Definition:**
Practice questions to reinforce learning.

**Example 1 – Simple JOIN**
```sql
SELECT s.name, t.subject
FROM students s
JOIN teachers t ON s.teacher_id = t.id;
```

**Example 2 – Aggregate**
```sql
SELECT grade, COUNT(*) AS total_students
FROM students
GROUP BY grade
HAVING COUNT(*) > 1;
```

**Example 3 – Conditional**
```sql
SELECT name,
CASE WHEN age > 18 THEN 'Adult' ELSE 'Minor' END AS category
FROM students;
```

**Notes:**
- Combine `JOIN`, `GROUP BY`, and `CASE` to build real reports.
- Try writing short, real-world queries as you study each topic.