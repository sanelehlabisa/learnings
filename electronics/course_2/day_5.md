# 🚀 Day 5 – Digital Interfaces & Robot Systems

Key ideas: **matrix inputs, bit manipulation, shift registers, sensor feedback, modular robot systems**

---

# 🔢 Base Numbering in Arduino

Numbers can be written in different bases.

| Base | Prefix | Example |
|-----|------|------|
| Binary | `B` | `B101010` |
| Octal | `0` | `077` |
| Decimal | none | `42` |
| Hexadecimal | `0x` | `0x2A` |

Example:
```cpp
int a = B1010;   // 10
int b = 012;     // 10
int c = 10;      // 10
int d = 0x0A;    // 10
````

Useful when working with:

* bit masks
* hardware registers
* shift registers

---

# 🔢 Keypad (Matrix Input)

Keypads reduce required pins using **row-column scanning**.

Concept:

```
Rows → inputs
Columns → outputs
```

When a key is pressed:

```
row ↔ column connection
```

Scanning process:

1️⃣ Set one column LOW
2️⃣ Read all rows
3️⃣ If row LOW → key detected
4️⃣ Move to next column

Example logic:

```cpp
for(int col = 0; col < 4; col++){
   setColumnLow(col);

   for(int row = 0; row < 4; row++){
      if(readRow(row) == LOW){
         // key pressed
      }
   }
}
```

Advantages:

* fewer pins
* scalable input system

Used in:

* calculators
* ATMs
* control panels

---

# 🔁 Shift Registers

Shift registers convert between **serial data** and **parallel outputs/inputs**.

Why useful:

* expand I/O pins
* control many LEDs/displays
* communicate with external devices

---

## 📤 Shift Out (Serial → Parallel)

Arduino sends bits one-by-one.

Example:

```cpp
int dataPin = 2;
int clockPin = 3;
int latchPin = 4;

digitalWrite(latchPin, LOW);
shiftOut(dataPin, clockPin, MSBFIRST, B10101010);
digitalWrite(latchPin, HIGH);
```

Flow:

```
Data bit → Clock pulse → Shift register moves bits
```

Use cases:

* LED arrays
* LED matrices
* display drivers

---

## 📥 Shift In (Parallel → Serial)

Reads multiple inputs through one data line.

Example:

```cpp
byte incoming;

digitalWrite(latchPin, LOW);
digitalWrite(latchPin, HIGH);

incoming = shiftIn(dataPin, clockPin, MSBFIRST);
```

Use cases:

* reading many switches
* digital sensors
* button panels

---

# 🧩 TM1638 Module

TM1638 integrates:

* 7-segment displays
* LEDs
* buttons
* shift communication interface

Uses **3 pins only**:

```
DATA
CLOCK
STROBE
```

---

## What You Can Build With It

Beyond simple display:

### 📊 Real-Time Telemetry

Display:

* robot speed
* battery voltage
* sensor values

---

### 🎮 Robot Control Panel

Buttons used to:

* select operating mode
* start/stop robot
* manual override

Display shows system state.

---

### 🧪 Sensor Monitor

Cycle through sensors:

```
IR distance
temperature
light
battery
```

Useful during debugging.

---

### 🧠 State Machine Interface

Buttons change robot state:

```
Explore
Avoid obstacle
Return home
Idle
```

Display shows current mode.

---

### ⏱ Timing & Counters

Applications:

* lap counter
* motor RPM display
* task timer

---

# 👁 Infrared Sensor

IR sensors emit infrared light and detect reflection.

Basic working:

```
IR LED → object → reflected light → photodiode
```

---

## Use Cases

### 📦 Object Detection

Detect nearby objects.

Used for:

* obstacle avoidance
* robot navigation

---

### 🔄 Wheel Speed Measurement

Use reflective marker on wheel.

Each pass:

```
sensor triggered → pulse counted
```

Speed calculation:

```
RPM = pulses / time
```

---

### 📏 Position Tracking

With encoder wheels:

```
distance = wheel_rotation × circumference
```

Used for:

* navigation
* odometry

---

# 🤖 2WD Robot Chassis System

Basic components:

```
2 DC motors
2 wheels
motor driver (H-bridge)
battery pack
Arduino
switch
chassis frame
```

Architecture:

```
Sensors → Arduino → Motor Driver → Motors
```

---

# ⚙ Motor Imperfections

Real systems are never perfect.

Problems:

### Motor Differences

No two motors spin exactly the same.

Effects:

```
robot drifts sideways
```

---

### Wheel Differences

Small diameter differences cause:

```
distance errors
```

Even 1 mm difference becomes large after long travel.

---

### Battery Voltage Drop

As battery drains:

```
motor speed decreases
```

---

### Surface Friction

Different surfaces change traction.

---

# 🧠 Improving Robot Intelligence

Sensors add **feedback control**.

Possible additions:

---

## 📏 Ultrasonic Sensor

Measure distance:

```
robot avoids obstacles
```

---

## 🔄 Wheel Encoders

Measure rotation precisely.

Enables:

```
speed control
distance tracking
closed-loop navigation
```

---

## 🧭 IMU (Gyroscope + Accelerometer)

Detect orientation.

Used for:

```
balance
turn accuracy
navigation
```

---

## ☀ Light Sensors

Robot can:

```
follow light
avoid light
detect environment
```

---

## 🎨 Line Sensors

Detect black/white surface.

Used for:

```
line-following robots
maze solving
```

---

# 🧠 Toward Smarter Robots

Future capabilities:

```
mapping environment
path planning
object detection
autonomous navigation
```

Achieved through:

```
multiple sensors
feedback control
state machines
sensor fusion
```

Robot intelligence grows as **sensing + control improves**.

---

# 🧩 Day 5 Core Themes

🔢 bit-level thinking

🔁 serial ↔ parallel 
data

⌨ matrix input systems

📡 sensor feedback

🤖 modular robot design

---