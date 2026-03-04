
# Day X – Core Control Concepts ⚔️🔥

---

# Variables 🧠

## Scope
- **Local** → exists inside `{ }` only  
- **Global** → declared outside functions, accessible everywhere  

```cpp
int globalVar = 10;   // global

void loop() {
   int localVar = 5;  // local
}
````

Use local when possible → safer, cleaner.

---

## Naming Convention

* clear + descriptive
* camelCase preferred

✅ `servoAngle`
❌ `x1`

You’re building systems — name things like an engineer.

---

## Data Types & Sizes

| Type    | Size             | Range          |
| ------- | ---------------- | -------------- |
| `byte`  | 1B               | 0–255          |
| `int`   | 2B (Arduino UNO) | -32k to 32k    |
| `long`  | 4B               | large integers |
| `float` | 4B               | decimals       |

Use smallest type that fits → saves memory.

---

# PWM ⚡

PWM = Fake analog using digital pulses.

Instead of voltage level → we change **duty cycle**.

```cpp
analogWrite(9, 128); // 50% duty cycle
```

Range:

```text
0–255
```

* 0 → 0%
* 255 → 100%

---

## PWM Pins (UNO)

```text
3, 5, 6, 9, 10, 11
```

Only these support `analogWrite()`.

---

# H-Bridge 🔁

Used to:

* Control DC motor direction
* Control motor speed (with PWM)

Concept:

```text
IN1 HIGH + IN2 LOW  → Forward
IN1 LOW  + IN2 HIGH → Reverse
```

Example:

```cpp
digitalWrite(IN1, HIGH);
digitalWrite(IN2, LOW);
analogWrite(ENA, 150); // speed
```

Used in:

* Robots
* Cars
* Linear actuators

---

# Servo Motor Control 🎯

Servo ≠ DC motor.

Uses PWM timing:

```text
20ms frame
1–2ms HIGH pulse
```

```cpp
digitalWrite(pin, HIGH);
delayMicroseconds(1500);
digitalWrite(pin, LOW);
delayMicroseconds(20000-1500);
```

* 1000 µs → one side
* 1500 µs → center
* 2000 µs → other side

Position is based on **pulse width**, not duty cycle %.

---

# Serial Communication 📡

Used for:

* Debugging
* Sending data to PC

```cpp
Serial.begin(9600);
Serial.println(value);
```

Flow:

```text
Arduino → UART → USB → PC Serial Monitor
```

Powerful debugging weapon.

---

# ADC 🎛️

Analog to Digital Converter.

Arduino UNO:

```text
10-bit ADC
0–1023
```

```cpp
int value = analogRead(A0);
```

Maps:

```text
0V → 0
5V → 1023
```

---

# Pull-Up Resistor 🔼

Prevents floating inputs.

Without pull-up:

```text
Pin reads random HIGH/LOW
```

With pull-up:

```cpp
pinMode(button, INPUT_PULLUP);
```

Logic becomes inverted:

* Pressed → LOW
* Released → HIGH

Stable systems require defined logic levels.

---

# Loops in Arduino 🔄

## loop()

Runs forever.

```cpp
void loop() {
   // repeated code
}
```

## for loop

```cpp
for(int i=0; i<10; i++) {
   Serial.println(i);
}
```

## while loop

```cpp
while(condition) {
   // repeat while true
}
```

Be careful:
Infinite loops block program flow.