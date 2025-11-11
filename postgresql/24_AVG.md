# ➗ Chapter 24 — AVG

**Syntax**
```sql
SELECT AVG(column_name) FROM table_name;
```

**Example**
```sql
SELECT AVG(age) AS AverageAge FROM students;
```

**Notes**
- Returns a decimal value.
- Can use with `GROUP BY` for averages per group.