# 🧱 Chapter 10 — ALTER COLUMN

**Change Column Type**
```sql
ALTER TABLE table_name
ALTER COLUMN column_name TYPE new_datatype;
```

**Example**
```sql
ALTER TABLE students
ALTER COLUMN grade TYPE VARCHAR(3);
```

**Rename Column**
```sql
ALTER TABLE students
RENAME COLUMN grade TO final_grade;
```

**Set Default Value**
```sql
ALTER TABLE students
ALTER COLUMN final_grade SET DEFAULT 'N/A''
```