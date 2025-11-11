# ➕ Chapter 22 — COUNT

**Syntax**
```sql
SELECT COUNT(column_name) FROM table_name;
SELECT COUNT(*) FROM table_name;
```

**Example**
```sql
SELECT COUNT(*) AS TotalStudents FROM students;
SELECT COUNT(DISTINCT grade) FROM students;
```

**Notes**
- `COUNT(*)` counts all rows, including duplicates.
- `COUNT(DISTINCT column)` counts unique values.