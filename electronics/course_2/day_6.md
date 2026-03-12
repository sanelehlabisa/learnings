# 🚀 Day 6 – Sensors, Modularity & Graphical Interfaces

Core ideas: **abstraction, reusable code, environment sensing, visual interfaces**

---

# 👁 Proximity Sensor

Detects **nearby objects without contact**.

Common types:
- **Infrared (IR)** reflection
- **Capacitive**
- **Inductive** (for metals)

Typical IR proximity working:

IR LED → emits light
Object reflects light
Photodiode receives reflection
Signal processed → object detected

Example use cases:

- obstacle detection 🤖
- hand detection ✋
- counting objects on conveyor 📦
- wheel rotation sensing ⚙️

Example read:

```cpp
int sensorPin = 7;

void loop(){
   int state = digitalRead(sensorPin);

   if(state == LOW){
      Serial.println("Object detected");
   }
}
````

---

# 🧩 Functions & Subroutines

Functions break programs into **reusable blocks**.

Benefits:

* cleaner code
* easier debugging
* modular design
* reusable logic

Example:

```cpp
void moveForward(){
   digitalWrite(IN1, HIGH);
   digitalWrite(IN2, LOW);
}
```

Usage:

```cpp
moveForward();
```

Functions can return values:

```cpp
int readSensor(){
   return analogRead(A0);
}
```

Good embedded programs rely heavily on **small focused functions**.

---

# 📚 Libraries in Arduino

Libraries provide **pre-written code for hardware devices**.

Instead of writing everything from scratch, we import a library.

Example:

```cpp
#include <Servo.h>
```

Create object:

```cpp
Servo myServo;
```

Setup:

```cpp
myServo.attach(9);
myServo.write(90);
```

Libraries simplify working with:

* displays
* sensors
* motors
* communication devices

Structure:

```
library.h
library.cpp
```

---

# 📡 Ultrasonic Sensor

Measures **distance using sound waves**.

Typical module: **HC-SR04**

Working principle:

```
1️⃣ send ultrasonic pulse
2️⃣ sound hits object
3️⃣ echo returns
4️⃣ time measured
```

Distance formula:

```
distance = (time × speed_of_sound) / 2
```

Speed of sound ≈ **343 m/s**

---

Example code:

```cpp
int trigPin = 9;
int echoPin = 10;

void loop(){

   digitalWrite(trigPin, LOW);
   delayMicroseconds(2);

   digitalWrite(trigPin, HIGH);
   delayMicroseconds(10);
   digitalWrite(trigPin, LOW);

   long duration = pulseIn(echoPin, HIGH);

   int distance = duration * 0.034 / 2;

   Serial.println(distance);
}
```

Typical uses:

* robot obstacle avoidance 🤖
* parking sensors 🚗
* liquid level measurement 🧪
* distance measurement 📏

---

# 🖥 TFT Display

TFT = **Thin Film Transistor display**

Features:

* full color graphics
* text
* shapes
* images
* touch interaction (on some models)

Unlike LCD text displays, TFT allows **graphical interfaces**.

---

## Basic TFT Setup

Common libraries:

```cpp
#include <Adafruit_GFX.h>
#include <Adafruit_ILI9341.h>
```

Example initialization:

```cpp
#define TFT_CS 10
#define TFT_DC 9

Adafruit_ILI9341 tft(TFT_CS, TFT_DC);

void setup(){
   tft.begin();
   tft.fillScreen(ILI9341_BLACK);
}
```

---

## Drawing Text

```cpp
tft.setCursor(20,20);
tft.setTextColor(ILI9341_GREEN);
tft.setTextSize(2);
tft.print("Robot Ready");
```

---

## Drawing Shapes

```cpp
tft.drawRect(10,10,100,50,ILI9341_WHITE);
tft.fillCircle(60,80,20,ILI9341_RED);
```

Useful for:

* dashboards
* robot interfaces
* sensor displays
* mini games

---

# ✋ Touchscreen Interface

Touch screens add **human interaction**.

User can press buttons on screen instead of physical buttons.

Typical libraries:

```cpp
#include <TouchScreen.h>
```

Touch reading example:

```cpp
TSPoint p = ts.getPoint();

if(p.z > 10){
   Serial.print("Touch X: ");
   Serial.println(p.x);
}
```

Detect button press area:

```cpp
if(p.x > 100 && p.x < 200 && p.y > 50 && p.y < 100){
   Serial.println("Button Pressed");
}
```

This allows building:

* on-screen buttons
* sliders
* menus

---

# 🧠 Example Robot Interface

TFT can display robot status:

```
Speed
Battery level
Sensor readings
Mode
```

Touchscreen controls:

```
Start robot
Stop robot
Manual control
Change mode
```

Example concept:

```
Sensors → Arduino → TFT display
Touch input → Arduino → Robot control
```

---

# 🧩 Day 6 Core Themes

📡 sensing the environment
🧩 modular software with functions
📚 reusable hardware libraries
📏 measuring distance
🖥 graphical robot interfaces
