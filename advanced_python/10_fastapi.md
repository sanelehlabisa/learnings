# **FastAPI – Modern Python Web APIs**

## **What is FastAPI?**

FastAPI is a  **high-performance** , **async-friendly** Python framework for building APIs.

It is built on **Starlette** (for the web parts) and **Pydantic** (for data validation).

✨ **Key advantages:**

* Extremely fast (near Node.js / Go speeds)
* Automatic docs (Swagger & ReDoc)
* Uses Python type hints for validation
* Async-first, but sync also supported
* Easy integration with  **databases** ,  **OAuth** ,  **background tasks** , etc.

---

# **Installation**

```bash
pip install fastapi
pip install "uvicorn[standard]"
pip install sqlalchemy
pip install pydantic
```

Run the server:

```bash
uvicorn main:app --reload
```

---

# **1️⃣ FastAPI Basics**

## **Create Your First App**

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello FastAPI!"}
```

---

## **HTTP Methods**

| Method            | Usage                 |
| ----------------- | --------------------- |
| `@app.get()`    | Retrieve data         |
| `@app.post()`   | Create data           |
| `@app.put()`    | Replace existing data |
| `@app.patch()`  | Update partially      |
| `@app.delete()` | Remove data           |

**Example**

```python
@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"id": item_id}
```

---

# **2️⃣ Pydantic Models (Validation Layer)**

FastAPI uses **Pydantic** to validate request/response data.

## **Define a Model**

```python
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int
    email: str
```

### **Use it in an API**

```python
@app.post("/users")
def create_user(user: User):
    return {"received": user}
```

✨ Automatically:

* Validates type
* Rejects missing fields
* Autogenerates documentation

---

# **Model Features Table**

| Feature              | Example                                |
| -------------------- | -------------------------------------- |
| Optional fields      | `age: int                              |
| Default values       | `active: bool = True`                |
| Nested models        | `class Order(BaseModel): item: Item` |
| Automatic conversion | `"42"`→ int                         |

---

# **3️⃣ Async vs Sync in FastAPI**

FastAPI supports both.

### **Async function (non-blocking)**

```python
@app.get("/async")
async def f():
    return {"msg": "async route"}
```

### **Sync function (blocking)**

```python
@app.get("/sync")
def f():
    return {"msg": "sync route"}
```

🔹 Use **async** when performing I/O (database, HTTP calls).

🔹 Use **sync** if doing CPU-heavy work (or wrap with `run_in_executor`).

---

# **4️⃣ Dependency Injection**

FastAPI has a simple but powerful dependency system.

## **Example**

```python
from fastapi import Depends

def get_token():
    return "my-token"

@app.get("/secure")
def secure(token = Depends(get_token)):
    return {"token": token}
```

⚡ Useful for:

* Auth
* Database sessions
* Caching
* Config loading

---

# **5️⃣ SQLAlchemy with FastAPI**

## **Database Setup**

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False)
Base = declarative_base()
```

---

## **Define a Database Model**

```python
from sqlalchemy import Column, Integer, String

class UserDB(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String)
```

---

## **Create DB Session Dependency**

```python
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

---

# **CRUD Example (Full Working Block)**

```python
from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

app = FastAPI()

@app.post("/users")
def create_user(user: User, db: Session = Depends(get_db)):
    db_user = UserDB(name=user.name, email=user.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.get("/users/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    return db.query(UserDB).filter(UserDB.id == user_id).first()
```

---

# **6️⃣ Auto Documentation**

FastAPI automatically generates docs:

* Swagger UI → `/docs`
* ReDoc → `/redoc`

No extra work — models and routes automatically appear.

---

# **7️⃣ Background Tasks**

Useful for emails, logs, processing.

```python
from fastapi import BackgroundTasks

def send_email(user_email):
    print("Sending email to", user_email)

@app.post("/register")
def register(email: str, background: BackgroundTasks):
    background.add_task(send_email, email)
    return {"message": "User registered!"}
```

---

# **8️⃣ Response Models**

Control what is returned.

```python
@app.get("/user/{id}", response_model=User)
def get_user(...):
    ...
```

👉 Protects sensitive fields

👉 Ensures consistent response shape

---

# **9️⃣ Error Handling**

```python
from fastapi import HTTPException

@app.get("/item/{id}")
def get_item(id: int):
    if id not in fake_db:
        raise HTTPException(status_code=404, detail="Not found")
    return fake_db[id]
```

---

# **Summary**

* 🧠 Uses **type hints** for validation
* ⚡  **Async-first** , very fast
* 🧩 Clear **routing with decorators**
* 🧱 Built on **Starlette + Pydantic**
* 🔧 Powerful **dependency injection**
* 🗂️ Integrates cleanly with SQLAlchemy
* 🧪 Auto-generated docs (Swagger, ReDoc)
