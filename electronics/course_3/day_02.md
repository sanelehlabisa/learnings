# 🚀 Day 2 
Motion Conversion, Motors & Feedback Systems

Core idea: **convert energy → motion → controlled movement**

---

# 🔺 Wedge

A wedge converts **linear force into sideways force**.

Concept:

```

Force ↓ → spreads sideways

```

Examples:
- knife
- axe
- chisel
- door stopper

Key idea:

```

long shallow wedge → less force needed
steep wedge → more force required

```

Wedges are one of the **six classical machines**.

---

# 🔩 Threads (Screw Mechanism)

Threads convert **rotational motion into linear motion**.

Example:

```

rotate screw → object moves forward

```

Applications:

- vises
- clamps
- jacks
- linear actuators

Advantages:

- high force
- precise movement
- self-locking (often)

Key property:

```

Thread pitch = distance moved per rotation

```

Smaller pitch → higher force, slower motion.

---

# ⚙️ Ball Screw Drive

A **ball screw** is an improved screw mechanism.

Structure:

```

screw shaft
ball bearings
nut housing

```

Balls roll between threads → reducing friction.

Benefits:

- very high efficiency
- precise positioning
- minimal wear

Used in:

- CNC machines
- 3D printers
- industrial robots
- linear motion systems

---

# ⚙️ Anti-Backlash Gears

Backlash = small **gap between gear teeth**.

Problem:

```

motor moves
output responds slightly later

```

This causes:

- positioning errors
- vibration
- reduced precision

Anti-backlash gears remove this gap using:

```

spring loaded dual gears
preloaded gears
split gear designs

```

Common in:

- precision robotics
- CNC machines
- camera systems

---

# 🔌 DC Brushed Motors

Most common robot motors.

Structure:

```

Rotor (armature)
Commutator
Brushes
Magnets

```

Working principle:

```

current in coil → magnetic field
interaction with magnets → rotation

```

Advantages:

- simple control
- inexpensive
- widely available

Used in:

- robots
- fans
- toys
- power tools

---

# ⚡ Back EMF (Electromotive Force)

When a motor spins, it also acts like a **generator**.

Effect:

```

rotation → voltage generated opposite to supply

```

Called **Back EMF**.

Properties:

```

motor speed ↑ → back EMF ↑

```

Result:

```

motor naturally stabilizes speed

```

Back EMF helps estimate **motor speed without sensors**.

---

# ⚡ Electrical Generation & 3-Phase AC Power

Generators convert **mechanical motion → electrical energy**.

Principle:

```

moving conductor in magnetic field → voltage generated

```

3-Phase AC power uses **three alternating signals**:

```

Phase A
Phase B
Phase C

```

Each phase shifted by **120°**.

Benefits:

- smoother power delivery
- efficient motors
- high power capability

Used in:

- industrial motors
- electric vehicles
- power grids

---

# 🔋 Regenerative Braking

Motors can operate as **generators during braking**.

Process:

```

moving motor → generates electricity
energy sent back to battery

```

Benefits:

- energy recovery
- reduced heat loss
- improved efficiency

Used in:

- electric cars
- elevators
- trains
- robotics systems

---

# 🎯 Servo & Feedback Systems

Servo systems use **feedback to control motion precisely**.

Structure:

```

Command → Controller → Motor → Sensor → Feedback

```

Sensors may include:

- encoders
- potentiometers
- gyroscopes

Example control loop:

```

target position
↓
controller compares error
↓
motor adjusts
↓
sensor measures position

```

This creates **closed-loop control**.

Benefits:

- high accuracy
- stable motion
- automatic correction

Used in:

- robot arms
- CNC machines
- drones
- camera stabilization

---

# 🧠 Day 3 Core Ideas

```

wedge and threads convert force
ball screws improve precision motion
anti-backlash gears increase accuracy
DC motors convert electricity to rotation
back EMF links motor speed and voltage
generators convert motion to electricity
regenerative braking recovers energy
servo systems use feedback for precision

```