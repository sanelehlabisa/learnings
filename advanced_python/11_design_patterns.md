# **Design Patterns in FastAPI (MVC + Visitor)**

## **📌 What Are Design Patterns?**

Design patterns are **reusable solutions** to common software design problems.

They are  **not code** , but **templates** for structuring your application.

### **Why Use Them?**

* Improve maintainability
* Separate responsibilities
* Encourage clean architecture
* Support scaling and teamwork

### **When to Use Them?**

* When an app grows in complexity
* When logic becomes hard to maintain
* When adding features without modifying core classes
* When structuring large web backends (e.g., FastAPI)

---

# **1️⃣ MVC Pattern (Model–View–Controller)**

FastAPI naturally fits the MVC architecture.

| Component            | Role                           | FastAPI Equivalent                  |
| -------------------- | ------------------------------ | ----------------------------------- |
| **Model**      | Data structure, DB persistence | Pydantic models / SQLAlchemy models |
| **View**       | Handles incoming requests      | `APIRouter`endpoints              |
| **Controller** | Business logic                 | Service classes                     |

### **Why MVC?**

* Clean separation of concerns
* Easy unit testing
* Logical project structure

---

## **✔ Basic MVC Example**

### **Model**

```python
# models/user_model.py
from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str
    email: str
```

### **Controller**

```python
# controllers/user_controller.py
class UserController:
    def __init__(self):
        self._users = []

    def add_user(self, user):
        self._users.append(user)
        return user

    def get_users(self):
        return self._users
```

### **View**

```python
# views/user_view.py
from fastapi import APIRouter
from models.user_model import User
from controllers.user_controller import UserController

router = APIRouter(prefix="/users", tags=["users"])
controller = UserController()

@router.post("/")
def create_user(user: User):
    return controller.add_user(user)

@router.get("/")
def list_users():
    return controller.get_users()
```

### **Main App**

```python
# main.py
from fastapi import FastAPI
from views import user_view

app = FastAPI()
app.include_router(user_view.router)
```

---

# **2️⃣ Visitor Pattern**

## **📌 Definition**

The **Visitor pattern** lets you **add new operations to existing classes**

**without modifying** those classes.

Perfect for:

* Logging
* Monitoring
* Metrics
* Exporting data
* Transformations

It respects the  **Open/Closed Principle** .

---

## **✔ Visitor Pattern – Basic Example**

### **Visitor Base**

```python
class Visitor:
    def visit(self, element):
        method = getattr(self, f"visit_{type(element).__name__}", self.generic_visit)
        return method(element)

    def generic_visit(self, element):
        raise NotImplementedError(f"No method for {type(element).__name__}")
```

### **Concrete Visitors**

```python
class UserVisitor(Visitor):
    def visit_User(self, user):
        return f"Visited User: {user.name}"

class OrderVisitor(Visitor):
    def visit_Order(self, order):
        return f"Visited Order ID: {order.order_id}"
```

### **Elements**

```python
class User:
    def __init__(self, name):
        self.name = name

class Order:
    def __init__(self, order_id):
        self.order_id = order_id
```

---

# **3️⃣ Integrating Visitor Pattern with FastAPI**

## **Goal:**

Add extra behavior (logging / metrics) **without modifying** User / Product models.

### **Product Model**

```python
class Product(BaseModel):
    id: int
    name: str
    price: float
```

### **Log Visitor**

```python
class LogVisitor:
    def visit_User(self, user):
        print(f"Logging user: {user.name}, email: {user.email}")

    def visit_Product(self, product):
        print(f"Logging product: {product.name}, price: {product.price}")
```

### **Controller Using Visitor**

```python
class LogController:
    def __init__(self):
        self.visitor = LogVisitor()

    def log_resource(self, resource):
        method = getattr(self.visitor, f"visit_{type(resource).__name__}", None)
        if method:
            method(resource)
        else:
            print(f"No visitor for {type(resource).__name__}")
```

---

# **4️⃣ Combining MVC + Visitor**

Extend the controller to automatically log new users.

```python
class UserControllerWithVisitor(UserController):
    def __init__(self):
        super().__init__()
        self.logger = LogVisitor()

    def add_user(self, user: User):
        self.logger.visit_User(user)   # visitor action
        return super().add_user(user)
```

Used in the view:

```python
controller = UserControllerWithVisitor()

@router.post("/")
def create_user(user: User):
    return controller.add_user(user)
```

---

# **5️⃣ Dynamic Resource Visitor (Metrics Example)**

```python
class MetricsVisitor:
    def visit_User(self, user):
        return {"type": "User", "metric": len(user.name)}

    def visit_Product(self, product):
        return {"type": "Product", "metric": product.price * 0.1}
```

Using it:

```python
resources = [
    User(name="Alice", email="alice@example.com"),
    Product(id=1, name="Laptop", price=1200)
]

visitor = MetricsVisitor()

for item in resources:
    method = getattr(visitor, f"visit_{type(item).__name__}")
    print(method(item))
```

---

# **Architectural Insights**

## **⭐ MVC Benefits**

* Clear separation (models, views, controllers)
* Easier debugging + testing
* More scalable project structure
* Great fit for large FastAPI apps

## **⭐ Visitor Benefits**

* Add new operations without editing classes
* Avoids cluttering models with extra methods
* Ideal for logging, metrics, exporting, or analytics
* Promotes clean extensibility

---

# **✅ Summary**

This chapter covered two core architectural patterns for FastAPI:

### **MVC Pattern**

* Organizes code into Models, Views, Controllers
* Keeps business logic separate from API routes
* Makes large apps maintainable and scalable

### **Visitor Pattern**

* Adds behavior **without modifying** core classes
* Ideal for cross-cutting concerns (logging, metrics, analytics)
* Encourages clean extensibility and open/closed design

Both patterns **work together** to create robust, modular FastAPI backends.
