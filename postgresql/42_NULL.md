# 🧩 Chapter 42: NULL Functions

**Definition:**
Functions for handling `NULL` values safely.

`🧾 COALESCE()`

Returns first non-null value.
```sql
SELECT name, COALESCE(phone, 'No Phone') AS contact
FROM students;
```

`⚙️ NULLIF()`

Returns NULL if two expressions are equal.
```sql
SELECT NULLIF(grade, 'A') AS result FROM students;
```

**Notes:**
- `COALESCE` is ideal for defaults.
- `NULLIF` helps avoid division errors.