# ⚙️ Chapter 30 — INNER JOIN

**Syntax**
```sql
SELECT columns
FROM table1
INNER JOIN table2
ON table1.column = table2.column;
```

**Example**
```sql
SELECT 
    students.name AS student_name,
    teachers.name AS teacher_name,
    teachers.subject
FROM students
INNER JOIN teachers
ON students.teacher_id = teachers.id;
```

**Notes**
- Excludes rows without matching keys.
- Use INNER JOIN when you want results `only where a valid relationship exists`.
- Perfect for linking foreign key relationships.