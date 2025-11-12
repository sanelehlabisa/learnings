# 🧩 Virtual Environments

**Definition:** A virtual environment is an isolated Python sandbox with its own interpreter and site-packages — preventing dependency conflicts between projects.

**Checking Python Setup**
```bash
# Check path (Linux/Mac)
which python

# Check version
python --version
```

---

## 🧱 Using `venv`

**Install:**
```bash
python -m pip install venv
```

**Create:**
```bash
python -m venv .venv
# or for specific version
python3.10 -m venv .venv310
```

**Activate:**
```bash
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows
```

**Install dependencies:**
```bash
.venv/bin/python -m pip install numpy pandas matplotlib rich
# or if you already have the requirements.txt
venv/bin/python -m pip install -r requirements.txt
```

**Freeze requirements:**
```bash
pip freeze > requirements.txt
```

**Run script:**
```bash
python script.py
# or
.venv/bin/python script.py
```

**Deactivate**
```bash
deactivate
```

---

# 🪄 Poetry (Modern Dependency Manager)

**Install:**
```bash
curl -sSL https://install.python-poetry.org | python3 -
```

**Initialize project:**
```bash
poetry init
# will ask some questions and generates pyproject.toml
```

**Add dependencies:**
```bash
poetry add numpy pandas matplotlib rich
# or
poetry install
```

**Run scripts inside Poetry env:**
```bash
poetry run python <script.py>
```

---

# 🐍 Pyenv (Manage Python Versions)

**Definition:** `pyenv` lets you install and switch between multiple Python versions.

**Install (on Linux/Mac):**
```bash
curl https://pyenv.run | bash
```

**Usage:**
```bash
# List available insatllable versions
pyenv versions

# List host versions
pyenv versions

# Install a specific version
pyenv install 3.12.2

# Set default Python globally
pyenv global 3.12.2

# Set version per project
pyenv local 3.12.2
```

---

# ⚙️ Why Virtual Environments Matter

- 🧠 Avoid dependency conflicts (e.g., Django 4 vs Django 5).
- 🚀 Keep projects portable and reproducible.
- 🧱 Ensure consistent builds in CI/CD or Docker.
- 🔒 Prevent system-wide package corruption.

---

# 🧠 Summary

| Tool     | Purpose                  | Key Command            |
| -------- | ------------------------ | ---------------------- |
| `venv`   | Built-in isolation       | `python -m venv .venv` |
| `poetry` | Dependency + env manager | `poetry install`       |
| `pyenv`  | Manage Python versions   | `pyenv install 3.12.2` |
