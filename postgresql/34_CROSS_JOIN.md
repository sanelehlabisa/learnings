# 🔄 Chapter 34: CROSS JOIN

**Definition:**
Creates every possible combination of rows between two tables.

**Syntax:**
```sql
SELECT columns
FROM tableA
CROSS JOIN tableB;
```

**Example:**
```sql
SELECT students.name, teachers.subject
FROM students
CROSS JOIN teachers;
```

**Notes:**
- No ON condition used.
- Total rows = A × B.
- Use for testing, permutations, or generating grids.