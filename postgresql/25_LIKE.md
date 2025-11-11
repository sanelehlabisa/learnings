# 🔍 Chapter 25 — LIKE

**Syntax**
```sql
SELECT * FROM table_name
WHERE column_name LIKE 'pattern';
```

**Wildcards**
| Symbol | Meaning |
| --- | --- |
| % | Zero or more chars |
| _ | Exactly one char |

**Examples**
```sql
SELECT * FROM students
WHERE name LIKE 'J%';   -- Starts with J

SELECT * FROM students
WHERE name LIKE '%son'; -- Ends with son

SELECT * FROM students
WHERE name LIKE '_an';  -- Second and third letters: a, n
```

**Notes**
- Case-sensitive in PostgreSQL by default.
- Combine with `NOT LIKE` to exclude patterns.