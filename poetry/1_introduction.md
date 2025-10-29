# Introduction to Poetry

Poetry is a **modern Python dependency and packaging manager** that simplifies project setup, dependency tracking, virtual environment handling, and publishing.

## Why Poetry?

- **Unified workflow** — replaces `pip`, `virtualenv`, and `setuptools` with one tool.
- **Reproducible builds** — uses `poetry.lock` to ensure consistent environments.
- **Project isolation** — each project gets its own virtual environment.
- **Clean metadata** — defines everything in one `pyproject.toml` file.

## Comparison to Traditional Tools

| Task | Traditional Way | With Poetry |
|------|------------------|--------------|
| Manage dependencies | `pip install ...` + `requirements.txt` | `poetry add ...` |
| Create virtualenv | `python -m venv venv` | Automatically handled |
| Lock dependencies | Manual or `pip freeze` | Automatic via `poetry.lock` |
| Publish package | `twine upload dist/*` | `poetry publish` |

## How Poetry Fits into Modern Development

Poetry aligns well with tools like:
- **Docker** (simplifies dependency installs in containers)
- **CI/CD pipelines** (reproducible environments)
- **PyPI publishing** (automated packaging)

Poetry makes Python dependency management **as clean as Node’s npm** or **Rust’s cargo**.

---

✅ **Next Step:**  
Read `2_pyproject_toml.md` to understand the heart of a Poetry project — the configuration file.
