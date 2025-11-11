# ➕ Chapter 8 — ADD COLUMN

**Add New Column**
```sql
ALTER TABLE table_name
ADD COLUMN column_name datatype;
```

**Example**
```sql
ALTER TABLE students 
ADD COLUMN email VARCHAR(100);
```

**Add Multiple Columns**
```sql
ALTER TABLE students
ADD COLUMN address TEXT,
ADD COLUMN enrolled_date DATE;
```

**Notes**
- New columns can have **DEFAULT** values.
- Use **NOT NULL** only if all existing rows can satisfy that constraint.