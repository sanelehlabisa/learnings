# Poetry & pyproject.toml — Quick Reference

---

## ⚙️ Project Setup

| Action | Command |
|--------|----------|
| Create new project | `poetry new my_project` |
| Init in existing dir | `poetry init` |
| Set Python version | `poetry env use python3.13` |
| Use in-project venv | `poetry config virtualenvs.in-project true` |

---

## 🧩 Dependencies

| Action | Command |
|--------|----------|
| Add dependency | `poetry add torch torchvision` |
| Add dev dependency | `poetry add pytest --group dev` |
| Remove dependency | `poetry remove pandas` |
| Install all deps | `poetry install` |
| Update all deps | `poetry update` |
| Lock dependencies | `poetry lock` |
| Export for Docker/pip | `poetry export -f requirements.txt -o requirements.txt` |

---

## 🐍 Virtual Environment

| Action | Command |
|--------|----------|
| Activate | `poetry shell` |
| Deactivate | `exit` |
| Show info | `poetry env info` |
| List envs | `poetry env list` |
| Remove env | `poetry env remove python` |

---

## 🧱 Build & Publish

| Action | Command |
|--------|----------|
| Build package | `poetry build` |
| Publish to PyPI | `poetry publish --build` |
| Test publish | `poetry publish --build -r testpypi` |

---

## 🧠 Common pyproject.toml Fields

```toml
[tool.poetry]
name = "my_project"
version = "0.1.0"
description = "Short project summary"
authors = ["Your Name <you@email.com>"]
readme = "README.md"
license = "MIT"
repository = "https://github.com/you/my_project"
packages = [{ include = "my_project" }]

[tool.poetry.dependencies]
python = ">=3.13,<4.0"
numpy = "^2.0"

[tool.poetry.group.dev.dependencies]
pytest = "^8.0"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
```

---

## 🧭 Typical Full Workflow

```bash
poetry init
poetry config virtualenvs.in-project true
poetry env use python3.13
poetry add torch torchvision
poetry shell
poetry run python main.py
poetry build
poetry publish
```

---

✅ **That’s it!**
With these commands + the TOML structure, you can manage, isolate, build, and publish any Python project cleanly using Poetry.