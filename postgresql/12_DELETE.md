# 🗑️ Chapter 12 — DELETE

**Syntax**
```sql
DELETE FROM table_name
WHERE condition;
```

**Example**
```sql
DELETE FROM students
WHERE age < 18;
```

**Delete All Rows**
```sql
DELETE FROM students;
```

**Notes**
- Without **WHERE**, all rows will be deleted.