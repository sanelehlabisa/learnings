# The pyproject.toml File

The `pyproject.toml` is the **core configuration file** for modern Python projects.  
It defines project metadata, dependencies, build system info, and Poetry settings — all in one place.

---

## 🧠 What It Is

- Introduced by **PEP 518** as a standard for Python project configuration.  
- TOML = *Tom’s Obvious, Minimal Language* (a simple, human-readable format).
- Used by multiple tools (`poetry`, `black`, `ruff`, `pytest`, etc.).

In short: it replaces `setup.py`, `setup.cfg`, and `requirements.txt`.

---

## ⚙️ Basic Structure

A minimal example:

```toml
[tool.poetry]
name = "my_project"
version = "0.1.0"
description = "A simple Python app"
authors = ["Your Name <you@example.com>"]
readme = "README.md"

[tool.poetry.dependencies]
python = "^3.13"
requests = "^2.32.0"

[tool.poetry.group.dev.dependencies]
pytest = "^8.0.0"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
```

---

## 📁 Key Sections

| Section                                | Purpose                                                      |
| -------------------------------------- | ------------------------------------------------------------ |
| `[tool.poetry]`                        | Project metadata (name, version, authors, description).      |
| `[tool.poetry.dependencies]`           | Runtime dependencies (installed when you deploy or run).     |
| `[tool.poetry.group.dev.dependencies]` | Dev-only dependencies (tests, linters, docs, etc.).          |
| `[build-system]`                       | Required by PEP 517 — tells Python how to build the package. |
| `[tool.poetry.scripts]`                | Define CLI entry points for your package.                    |

## 💡 Tips

- You can lock dependencies with:

```bash
poetry lock
```

- The file is versioned with your project — no need for `requirements.txt`.
- To export a `requirements.txt` (for Docker or legacy tools):

```bash
poetry export -f requirements.txt --output requirements.txt
```

- Always commit both pyproject.toml and poetry.lock.

## 🧩 Example with Extras

```toml
[tool.poetry.dependencies]
python = "^3.13"
requests = "^2.32.0"
fastapi = { version = "^0.110.0", extras = ["all"] }
```

✅ **Next Step:**
Move on to `3_poetry_basics.md`
 to learn the main Poetry CLI commands for managing environments and dependencies.