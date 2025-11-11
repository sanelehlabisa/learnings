# 🌐 Chapter 33: FULL OUTER JOIN

**Definition:**
Combines LEFT + RIGHT JOIN → returns all rows from both tables.
Unmatched data from either side shows as `NULL`.

**Syntax:**
```sql
SELECT columns
FROM tableA
FULL OUTER JOIN tableB
ON tableA.id = tableB.id;
```

**Example:**
```sql
SELECT students.name, teachers.subject
FROM students
FULL OUTER JOIN teachers
ON students.class_id = teachers.class_id;
```

**Notes:**
- Shows all records — matched or not.
- Not supported in all SQL engines (e.g., MySQL needs `UNION` trick).