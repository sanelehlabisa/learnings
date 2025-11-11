# 🧩 Chapter 31: LEFT JOIN

**Definition:**
Returns all rows from the left table and matching rows from the right. If no match → `NULL` on right side.

**Syntax:**
```sql
SELECT columns
FROM tableA
LEFT JOIN tableB
ON tableA.id = tableB.id;
```

**Example:**
```sql
SELECT students.name, teachers.subject
FROM students
LEFT JOIN teachers
ON students.class_id = teachers.class_id;
```

**Notes:**
- Keeps all rows from left table.
- Unmatched right rows show NULL.
- Useful for showing “all X even if no Y”.