# 🏗️ Chapter 13 — DROP TABLE

**Syntax**
```sql
DROP TABLE table_name;
```

**Example**
```sql
DROP TABLE students;
```

**Notes**
- It's irreversable and will delete table and all its data.
- Use **IF EXISTS** to avoid errors:
```sql
DROP TABLE IF EXISTS students;
```