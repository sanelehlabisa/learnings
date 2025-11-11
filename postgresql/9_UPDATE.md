# 🔁 Chapter 9 — UPDATE

**Syntax**
```sql
UPDATE table_name
SET column_1 = value_1, column_2 = value_2, ...
WHERE condition;
```

**Example**
```sql
UPDATE students
SET grade = 'A+'
WHERE name = 'Mary';
```

**Update All Rows**
```sql
UPDATE student
SET grade = 'A';
```

**Notes**
- Always include a **WHERE** clause unless you want to modify all rows.