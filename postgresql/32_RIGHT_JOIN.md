# 🔁 Chapter 32: RIGHT JOIN

**Definition:**
Opposite of `LEFT JOIN`. Returns all rows from the right table and matching ones from the left.

**Syntax:**
```sql
SELECT columns
FROM tableA
RIGHT JOIN tableB
ON tableA.id = tableB.id;
```

**Example:**
```sql
SELECT students.name, teachers.subject
FROM students
RIGHT JOIN teachers
ON students.class_id = teachers.class_id;
```

**Notes:**
- Keeps all rows from **right** table.
- Unmatched left rows show `NULL`.
- Used when right table is primary focus.