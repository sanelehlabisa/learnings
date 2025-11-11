# ⚙️ Chapter 2 — Install
## Linux

**Download and Install Postgres:**
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
```

**Start service:**
```bash
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

## Windows / macOS

**Use the [EDB installer](https://www.enterprisedb.com/downloads/postgres-postgresql-downloads):**
- Choose default port (5432) and admin password.
- Launch pgAdmin 4 after setup.