# 🧩 Chapter 43: PostgreSQL Practice & Quiz

Practical hands-on exercises to solidify understanding of **PostgreSQL syntax, queries, and logic**.
Write your answers in the spaces provided — no solutions here, so you can challenge your future self. 💪

## 🟢 Group 1: Basics & Data Setup

**Goal:** Learn to create tables, insert data, and query results.

### Q1. Create Tables
Create two tables:
- `students (id SERIAL PRIMARY KEY, name VARCHAR(50), age INT, grade CHAR(2), teacher_id INT)`
- `teachers (id SERIAL PRIMARY KEY, name VARCHAR(50), subject VARCHAR(50))`

*✏️ Your Answer:*
```sql
-- Write CREATE TABLE statements here
```

---

### Q2. Insert Sample Data
Insert at least 5 students and 3 teachers into the tables above.

*✏️ Your Answer:*
```sql
-- INSERT statements
```
---

### Q3. Basic Selection
List all students with their names and grades, sorted alphabetically by name.

*✏️ Your Answer:*
```sql
-- SELECT statement
```
---

### Q4. Filtering
Find students with grades higher than `'B'` (lexically).

*✏️ Your Answer:*
```sql
-- WHERE + comparison
```
---

### Q5. Update and Delete
- Update a student’s grade.
- Delete a teacher whose subject is 'History'.

*✏️ Your Answer:*

-- UPDATE
-- DELETE

🟡 Group 2: Joins & Aggregations

Goal: Practice table relationships, grouping, and filtering results.

Q6. Simple INNER JOIN
Return a list of students with their assigned teacher’s name and subject.

✏️ Your Answer:

-- INNER JOIN


Q7. LEFT JOIN
Show all students and their teachers (even those without an assigned teacher).

✏️ Your Answer:

-- LEFT JOIN


Q8. COUNT by Grade
Count how many students are in each grade.

✏️ Your Answer:

-- GROUP BY + COUNT


Q9. HAVING Filter
Show only grades that have more than 2 students.

✏️ Your Answer:

-- GROUP BY + HAVING


Q10. Aggregate and Sort
List average student age per grade, sorted by highest average first.

✏️ Your Answer:

-- AVG + ORDER BY

🟠 Group 3: Subqueries & Conditions

Goal: Use subqueries, conditional logic, and filtering.

Q11. Subquery in WHERE
Find all students older than the average age of all students.

✏️ Your Answer:

-- Subquery with AVG


Q12. EXISTS Clause
Show all teachers who currently have at least one student assigned.

✏️ Your Answer:

-- EXISTS


Q13. IN / ANY / ALL
Find students whose age matches any teacher’s ID (test query).

✏️ Your Answer:

-- ANY or IN usage


Q14. CASE Expression
Label students as:

'Minor' if age < 18

'Adult' if age ≥ 18

✏️ Your Answer:

-- CASE WHEN ... THEN ...


Q15. NULL Functions
Show teacher names, replacing NULL subjects with 'Unassigned'.

✏️ Your Answer:

-- COALESCE()

🔵 Group 4: Advanced & Realistic Scenarios

Goal: Simulate real SQL challenges, reports, and logic chaining.

Q16. UNION Query
Return all distinct names from both students and teachers.

✏️ Your Answer:

-- UNION


Q17. FULL OUTER JOIN
List all students and teachers, showing NULL where no match exists.

✏️ Your Answer:

-- FULL OUTER JOIN


Q18. Nested Subquery with Aggregate
Show the oldest student(s) by comparing each student’s age to the maximum age.

✏️ Your Answer:

-- MAX + Subquery


Q19. Derived Table / CTE
Use a CTE (WITH clause) to first calculate average grade per teacher,
then show only those with an average above 75%.

✏️ Your Answer:

-- WITH ... SELECT ...


Q20. Complex Report
Combine multiple techniques:
List each teacher with:

Number of students assigned

Average student age

Label (High, Medium, Low) based on count thresholds.

✏️ Your Answer:

-- JOIN + GROUP BY + CASE

🧩 Optional Challenge (for deeper mastery)

Q21. Triggers & Constraints
Create a trigger that automatically updates a “last_modified” timestamp whenever a student’s record changes.

✏️ Your Answer:

-- CREATE TRIGGER + FUNCTION


Q22. Index & Performance
Create an index on students(teacher_id) and explain why it improves join performance.

✏️ Your Answer:

-- CREATE INDEX


Q23. Backup & Restore
Write commands to back up your school database and restore it later.

✏️ Your Answer:

# pg_dump and psql restore