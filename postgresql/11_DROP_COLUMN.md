# ❌ Chapter 11 — DROP COLUMN

**Syntax**
```sql
ALTER TABLE table_name
DROP COLUMN column_name;
```

**Example**
```sql
ALTER TABLE students;
ROP COLUMN email;
```

**Notes**
- Use with caution because **data in the column will be permanently deleted.**
- We can also dorp multiple columns:
```sql
ALTER TABLE students
DROP COMLUMN address,
DROP COLUMN enrolled_date;
```