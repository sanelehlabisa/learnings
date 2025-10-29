# Poetry Basics

Poetry is a **dependency manager and build tool** for Python.  
It simplifies packaging, dependency isolation, and publishing — no manual `venv` or `pip install` needed.

---

## ⚙️ Project Setup

**Create a new project:**
```bash
poetry new my_project
```

**Initialize Poetry in an existing project:**
```bash
poetry init
```

This creates `pyproject.toml` interactively.

---

## 🐍 Python Version & Environments

**Specify a Python version:**
```bash
poetry env use python3.13
```

**Activate environment:**
```bash
poetry shell
```

**Deactivate environment:**
```bash
exit
```

**Check active environment:**
```bash
poetry env info
```

**Remove environment:**
```bash
poetry env remove python
```

**List all virtual environments:**
```bash
poetry env list
```
💡 Poetry automatically manages `.venv` inside your project if you enable:
```bash
poetry config virtualenvs.in-project true
```

---

## 📦 Dependencies

**Adding packages:**
```bash
poetry add <pkg-1> <pkg-2> ... <pkg-n>
```

**Adding dev packages:**
```bash
poetry add <pkg-1> <pkg-2> ... <pkg-n>  --group dev
```

**Removing packages:**
```bash
poetry remove <pkg-1> <pkg-2> ... <pkg-n>
```

**Installing dependencies from `pyproject.toml`:**
```bash
poetry install
```

**Updating dependencies:**
```bash
poetry update
```

---

## 🧩 Running Code

**Run a Python script inside Poetry env:**
```bash
poetry run python main.py
```

**Run arbitrary command:**
```bash
poetry run pytest
```

---

## 🔒 Locking Dependencies

**Create/update lock file:**
```bash
poetry lock
```

**Reinstall exactly from lock file:**
```bash
poetry install --no-root
```

---

## 🧱 Building and Publishing

**Build distribution packages:**
```bash
poetry build
```

**Publish to PyPI:**
```bash
poetry publish --build
```

You can test publishing with TestPyPI first.

## 📤 Exporting for Docker or Legacy Tools

**Export to `requirements.txt`:**
```bash
poetry export -f requirements.txt --output requirements.txt
```

## 🧭 Typical Workflow

```bash
poetry init
poetry env use python3.13
poetry add torch torchvision
poetry install
poetry run python train.py
poetry build
poetry publish
```

---

✅ **Next Step:**
Move on to `4_summary.md` for a compact reference of all Poetry commands and configuration tips.