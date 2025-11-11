# 🔎 Chapter 16 — SELECT

**Syntax**
```sql
SELECT column1, column2, ...
FROM table_name;
```

**Examples:** Read all columns
```sql
SELECT * FROM students;
```

**Specific columns:**
```sql
SELECT name, grade FROM students;
```

**Notes**
- The `*` selects all columns.
- Always choose only the columns you need fpr better performance.