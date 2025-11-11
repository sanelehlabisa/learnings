# 🪣 Chapter 6 — INSERT INTO

**Syntax**
```sql
INSERT INTO table_name (column1, column2, ...)
VALUES (value1, value2, ...);
```

**Example**
```sql
INSERT INTO students (name, age, grade)
VALUES ('John Doe', 18, 'A');
```

**Insert Multiple Rows**
```sql
INSERT INTO students (name, age, grade)
VALUES 
  ('Mary', 19, 'B'),
  ('James', 17, 'A');
```

**Notes**
- Order of values must match the order of columns.
- You can omit the column list **only if** inserting values for all columns in order.