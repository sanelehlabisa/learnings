# 🔗 Chapter 29 — Joins

**Common Join Types**
| Type | Description |
| --- | --- |
| INNER JOIN | Matches in both tables |
| LEFT JOIN | All from left + matches from right |
| RIGHT JOIN | All from right + matches from left |
| FULL JOIN | All from both sides |
| CROSS JOIN | All combinations |

**Example Setup**
```sql
CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50),
    age INT,
    grade CHAR(2),
    teacher_id INT
);

CREATE TABLE teachers (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50),
    subject VARCHAR(50)
);

-- To define a relationship:

ALTER TABLE students
ADD CONSTRAINT fk_teacher
FOREIGN KEY (teacher_id)
REFERENCES teachers(id);
```

**Example Query**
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
- Joins are essential for `multi-table queries`.
- The relationship is usually formed via a `foreign key`.