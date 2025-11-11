# 🚀 Chapter 3 — Get Started

**Access PostgreSQL Shell**
```bash
sudo -u postgres psql
```

**Create User & Database**
```sql
CREATE USER myuser WITH PASSWORD 'mypassword';
CREATE DATABASE mydb OWNER myuser;
```

**Connect to Database**
```bash
psql -U myuser -d mydb
```

**Exit Shell**
```sql
\q
```
