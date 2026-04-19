# ⚙️ Day 6 - Actuation, Balance & Position Sensing


# ⚡ Solenoid (Electrical → Mechanical)

### 🧠 Core Idea
Current → magnetic field → **linear motion**

---

## ⚙️ How It Works
- Coil energized → magnetic field  
- Pulls metal plunger inward  

✔ Fast  
✔ Simple ON/OFF  
❌ No position control  

---

## 🎯 Applications
- Valves (fluid control)  
- Door locks  
- Relays  

---

# 🌬️ Pneumatic Systems

### 🧠 Core Idea
Use **compressed air** to create motion

---

## ⚙️ Components
- Compressor 🌀  
- Valves 🔀  
- Tubing 🧵  
- Cylinders ⚙️  

---

## 🎯 Characteristics
✔ Clean  
✔ Fast  
❌ Less precise (compressible air)

---

# 📏 Measuring Force (Cylinder)

### 🧠 Core Equation
```

Force = Pressure × Area

```

---

## 🔍 Methods
- Pressure sensor + known piston area  
- Load cell (direct measurement)

---

## 🎯 Insight
- Bigger piston → more force  
- Higher pressure → more force  

---

# 💪 Air Muscle (Soft Actuator)

### 🧠 Core Idea
Inflate → contracts → pulls load

---

## ⚙️ Behavior
- Acts like **biological muscle**
- Nonlinear response

✔ Lightweight  
✔ Smooth motion  
❌ Hard to control precisely  

---

# ⚖️ Counterweight & Balance

### 🧠 Core Idea
Reduce required force by balancing loads

---

## ⚙️ Principle
```

Torque = Force × Distance

```

---

## 🎯 Use
- Robot arms 🤖  
- Cranes  
- Lifting systems  

✔ Less motor effort  
✔ Energy efficient  

---

# 🌀 Springs & Animatronics

### 🧠 Core Idea
Store & release energy

---

## 📐 Equation
```

F = kx

```

---

## 🎯 Use
- Smooth motion  
- Shock absorption  
- Return mechanisms  

🧠 In animatronics:
→ springs + motors = lifelike movement

---

# 📡 Resolvers (Position Sensors)

### 🧠 Core Idea
Analog device measuring **angle via electromagnetic coupling**

---

## ⚙️ How It Works
- Excitation signal applied  
- Outputs sine & cosine signals  
- Angle derived from ratio

---

## 🎯 Features
✔ Robust  
✔ High accuracy  
✔ Works in harsh environments  

---

# 🔁 Reading Resolvers (with Hysteresis)

### 🧠 Problem
Noise → unstable readings

---

## ✅ Solution: Hysteresis
Use two thresholds:

```

ON threshold > OFF threshold

```

---

## 🎯 Effect
✔ Stable signal  
✔ Prevents rapid switching  

---

# 🧠 Big Picture

- Solenoids → simple actuation ⚡  
- Pneumatics → fast fluid motion 🌬️  
- Cylinders → force generation ⚙️  
- Balance → reduce effort ⚖️  
- Springs → energy storage 🌀  
- Resolvers → precise position 📡  

👉 Systems =  
**Actuation + Physics + Feedback**