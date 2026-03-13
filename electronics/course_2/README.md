# Digital Electronics
> From fundamentals to embedded systems and robotics

---

## Table of Contents
1. [Number Systems & Data Representation](#1-number-systems--data-representation)
2. [Logic Gates & Boolean Algebra](#2-logic-gates--boolean-algebra)
3. [Sequential Logic & Memory](#3-sequential-logic--memory)
4. [Memory Types](#4-memory-types)
5. [Digital Communication](#5-digital-communication)
6. [Microprocessors vs Microcontrollers](#6-microprocessors-vs-microcontrollers)
7. [Microcontroller Architecture](#7-microcontroller-architecture)
8. [PIC Assembly Programming](#8-pic-assembly-programming)
9. [Arduino & Embedded C](#9-arduino--embedded-c)
10. [Sensors](#10-sensors)
11. [Displays & Human Interface](#11-displays--human-interface)
12. [Actuators & Output Devices](#12-actuators--output-devices)
13. [Robot Systems](#13-robot-systems)
14. [Mental Model](#14-mental-model)
15. [Applications](#15-applications)

---

## 1. Number Systems & Data Representation

### Bases

| Base | Name | Digits | Prefix |
|------|------|--------|--------|
| 2 | Binary | 0–1 | `0b` / `B` |
| 8 | Octal | 0–7 | `0` |
| 10 | Decimal | 0–9 | none |
| 16 | Hex | 0–9, A–F | `0x` |

Same value, different representations:
```
Binary:  B1010
Octal:   012
Decimal: 10
Hex:     0x0A
```

### Units

| Unit | Size |
|------|------|
| Bit | 1 binary state (0 or 1) |
| Nibble | 4 bits |
| Byte | 8 bits |
| Word | MCU-dependent (8/16/32 bits) |

**MSB** = most significant bit (highest position), **LSB** = least significant bit (position 0).

### Conversions

**Binary → Decimal:** sum of `bit × 2^position`
```
1011 = 1×8 + 0×4 + 1×2 + 1×1 = 11
```

**Binary → Hex:** group 4 bits per digit
```
1010 1111 = 0xAF
```

**Hex → Decimal:** sum of `digit × 16^position`

### Character Encoding

- **ASCII** — 7-bit, maps 128 characters. `65 = 'A'`
- **UTF-8** — variable-length, backward-compatible with ASCII, supports all languages

### Data Types in Embedded C

| Type | Size | Range |
|------|------|-------|
| `byte` / `uint8_t` | 1B | 0–255 |
| `int` | 2B (AVR) | −32768 to 32767 |
| `long` | 4B | ±2 billion |
| `float` | 4B | decimals |
| `bool` | 1B | true/false |

> Use the smallest type that fits — RAM is scarce on MCUs.

---

## 2. Logic Gates & Boolean Algebra

Digital circuits are built from transistors acting as switches. Gates are abstractions on top.

| Gate | Expression | HIGH when |
|------|-----------|-----------|
| NOT | `Y = Ā` | input LOW |
| AND | `Y = A·B` | all inputs HIGH |
| OR | `Y = A+B` | any input HIGH |
| NAND | `Y = A·B̄` | any input LOW |
| NOR | `Y = Ā+B̄` | all inputs LOW |
| XOR | `Y = A⊕B` | inputs differ |
| XNOR | `Y = A⊕B̄` | inputs match |

**NAND and NOR are universal** — any logic function can be built using only one of them.

### Boolean Laws (useful for circuit simplification)

```
A + 0 = A          A · 1 = A
A + 1 = 1          A · 0 = 0
A + A = A          A · A = A
A + Ā = 1          A · Ā = 0
De Morgan: A·B̄ = Ā + B̄
De Morgan: A+B̄ = Ā · B̄
```

### Combinational vs Sequential

| | Combinational | Sequential |
|--|---|---|
| Output depends on | Current inputs only | Inputs + past state |
| Memory | No | Yes |
| Examples | Gates, MUX, adder | Flip-flop, register, counter |

---

## 3. Sequential Logic & Memory

Sequential circuits require **feedback** — output loops back as input.

### SR Latch

| S | R | Q | State |
|---|---|---|-------|
| 0 | 0 | Q | Hold |
| 1 | 0 | 1 | Set |
| 0 | 1 | 0 | Reset |
| 1 | 1 | ? | Invalid — avoid |

### D Flip-Flop

Captures input `D` on a clock edge. Eliminates the invalid state.

```
On rising edge: Q = D
```

### Flip-Flop Types

| Type | Trigger | Use |
|------|---------|-----|
| SR | Level | Latches |
| D | Edge | Registers, storage |
| JK | Edge | Counters |
| T | Edge | Frequency division |

### Registers

`n` flip-flops = `n`-bit register. Stores data, addresses, or instructions inside the CPU.

### Counters

Registers that auto-increment on each clock cycle. Used for timing, frequency dividing, and address generation.

---

## 4. Memory Types

| Type | Volatile | Writable | Notes |
|------|----------|----------|-------|
| SRAM | Yes | Yes | Fastest, used in registers/cache |
| DRAM/RAM | Yes | Yes | Main memory in PCs |
| ROM | No | No | Fixed at manufacture |
| PROM | No | Once | Fuse-based |
| EEPROM | No | Yes (byte) | Slow write, unlimited reads |
| Flash | No | Yes (block) | SSDs, microcontrollers |

### Address & Data Bus

- **Address bus** — selects location. `n` bits → `2ⁿ` locations
- **Data bus** — transfers data. Width = word size

### MUX / DEMUX

- **MUX** — many inputs → one output (data selector)
- **DEMUX** — one input → many outputs (decoder/router)

---

## 5. Digital Communication

### Parallel vs Serial

| | Parallel | Serial |
|--|---|---|
| Wires | Multiple (one per bit) | 1–4 |
| Speed | Fast | Slower per wire |
| Distance | Short | Long |
| Example | Data bus | UART, SPI, I2C |

### Serial Protocols

| Protocol | Wires | Clock | Notes |
|---------|-------|-------|-------|
| UART | 2 (TX, RX) | None (async) | Simple, PC debug |
| SPI | 4 (MOSI, MISO, SCK, CS) | Yes (sync) | Fast, full-duplex |
| I2C | 2 (SDA, SCL) | Yes (sync) | Multi-device, address-based |
| USB | 4 | Embedded | High-speed, complex |
| CAN | 2 | None | Automotive, noise-tolerant |

### UART Basics

No shared clock — both sides agree on **baud rate** beforehand.
```cpp
Serial.begin(9600);   // 9600 bits/second
Serial.println("Hello");
```

---

## 6. Microprocessors vs Microcontrollers

### Key Difference

| | Microprocessor (MPU) | Microcontroller (MCU) |
|--|---|---|
| What it is | CPU only | CPU + RAM + Flash + Peripherals on one chip |
| Needs external | RAM, ROM, peripherals | Nothing (self-contained) |
| Power | Higher | Lower |
| Use case | General computing | Embedded control |
| Examples | Intel Core, ARM Cortex-A | PIC16, AVR, STM32, ESP32 |

### Common Microprocessors

| Processor | Architecture | Used In |
|-----------|-------------|---------|
| Intel Core i-series | x86-64 | PCs, laptops |
| AMD Ryzen | x86-64 | PCs, laptops |
| ARM Cortex-A53/A72 | ARMv8 | Raspberry Pi, phones |
| Apple M-series | ARM | Macs, iPads |
| RISC-V cores | RISC-V | Open-source embedded Linux |

### Common Microcontrollers

| MCU | Bits | Speed | Strengths |
|-----|------|-------|-----------|
| ATmega328 (Arduino UNO) | 8 | 16 MHz | Beginner-friendly |
| PIC16F series | 8 | 4–32 MHz | Industrial, low power |
| STM32 (ARM Cortex-M) | 32 | 72–480 MHz | Powerful, versatile |
| ESP32 | 32 | 240 MHz | Wi-Fi + Bluetooth built-in |
| RP2040 (Pi Pico) | 32 | 133 MHz | Dual-core, affordable |
| nRF52840 | 32 | 64 MHz | BLE, IoT |

### How a Microprocessor Is Used

A MPU needs external components:
```
MPU + RAM chip + ROM/Flash + Peripheral ICs + OS = Full System
```

Programming flow:
1. Write C/C++ or use OS (Linux)
2. Cross-compile on PC
3. Load via SD, JTAG, or network
4. OS boots → runs your program

On Raspberry Pi (ARM + Linux):
```bash
gcc -o myapp main.c
./myapp
```

---

## 7. Microcontroller Architecture

### Internal Blocks & Why They Exist

**CPU (Core)** — fetch → decode → execute loop. Runs your program.

**Flash (Program Memory)** — stores compiled code. Non-volatile, survives power-off.

**RAM (SRAM)** — holds variables, stack, buffers at runtime. Volatile.

**GPIO** — digital pins. Connect to LEDs, buttons, sensors.

**Timers** — count clock ticks independently of CPU. Used for delays, PWM, and periodic events without blocking.

**ADC** — converts analog voltage to digital number. Reads sensors.

**DAC** — converts digital number to analog voltage. Drives audio, motor control.

**Communication peripherals** — UART, SPI, I2C, USB. Talk to other devices.

**Watchdog Timer (WDT)** — resets MCU automatically if code gets stuck. Critical for reliability.

### Clock System

Clock defines instruction speed. Every timing-dependent operation (delays, baud rate, PWM) is derived from it.

```
Instruction cycle (PIC) = 4 / Fosc
```

Sources: internal RC oscillator (convenient), external crystal (precise).

### Execution Flow

```
Write code (C or ASM)
        ↓
Compile → HEX/BIN file
        ↓
Program Flash via JTAG / ICSP / USB bootloader
        ↓
Reset → PC = 0x0000
        ↓
Fetch → Decode → Execute → Repeat
```

### Harvard vs Von Neumann

| | Harvard | Von Neumann |
|--|---|---|
| Program + data memory | Separate | Shared bus |
| Used in | PIC, AVR, DSPs | x86 PCs |
| Benefit | Fetch instruction while accessing data | Simpler design |

### IDEs

| MCU Family | IDE |
|-----------|-----|
| PIC | MPLAB X |
| AVR / Arduino | Arduino IDE, Atmel Studio |
| STM32 | STM32CubeIDE |
| ARM (general) | Keil µVision, IAR |
| Multi-platform | VS Code + PlatformIO |

---

## 8. PIC Assembly Programming

PIC uses Harvard architecture, banked RAM, and a working register (W).

### Core Instructions

**Data movement**
```asm
movlw 0x55      ; load literal into W
movwf LATC      ; W → file register
movf  LATC,w    ; file register → W
```

**Arithmetic**
```asm
incf  LATC,f    ; increment file register
decfsz count,f  ; decrement, skip next if zero
addwf LATC,f    ; W + file register
```

**Bit manipulation**
```asm
bsf  LATC,0     ; set bit 0
bcf  LATC,0     ; clear bit 0
btfsc PORTB,1   ; skip if bit clear
btfss PORTB,1   ; skip if bit set
xorwf LATC,f    ; toggle bits
```

**Program flow**
```asm
goto  label     ; unconditional jump
call  subroutine
return
```

**Logical**
```asm
andwf f,d       ; mask bits
iorwf f,d       ; set bits
xorwf f,d       ; toggle bits
rlf   f,d       ; rotate left (shift LED pattern)
rrf   f,d       ; rotate right
```

### Variables (GPR)
```asm
cblock 0x70
    counter
    delay_var
endc
```

### Software Delay
```asm
movlw 0xFF
movwf counter
loop:
    decfsz counter,f
    goto loop
```

### Timer-Based Delay
```asm
banksel TMR0
movlw   0x00
movwf   TMR0
wait:
    btfss INTCON,T0IF
    goto  wait
bcf INTCON,T0IF
```

### Common Pitfalls

| Pitfall | Fix |
|---------|-----|
| Pins default analog | Clear `ANSELx` |
| Wrong bank | Use `banksel` before register access |
| Writing to PORT | Write to `LAT`, read from `PORT` |
| Button bounce | Delay + re-read or timer debounce |
| Wrong clock config | Set oscillator bits in configuration word |

---

## 9. Arduino & Embedded C

Arduino = AVR MCU + bootloader + C++ abstraction layer.

### Variables & Scope

```cpp
int globalVar = 10;   // accessible everywhere

void loop() {
    int localVar = 5; // dies after }
}
```

Use **local** by default. Name variables descriptively: `servoAngle` not `x1`.

### GPIO

```cpp
pinMode(13, OUTPUT);
digitalWrite(13, HIGH);
int state = digitalRead(2);
```

Behind the scenes: sets DDR and PORT registers on AVR.

### PWM (Fake Analog)

Varies duty cycle to simulate different voltages.
```cpp
analogWrite(9, 128);  // 50% duty cycle (0–255)
```

PWM pins on UNO: 3, 5, 6, 9, 10, 11

### ADC

```cpp
int value = analogRead(A0);  // 0–1023 (10-bit, 0–5V)
```

Formula: `Vin = (value / 1023.0) × Vref`

### Pull-Up Resistors

```cpp
pinMode(button, INPUT_PULLUP);
// Pressed = LOW, Released = HIGH
```

Without pull-up: floating pin reads random values.

### Loops

```cpp
for(int i = 0; i < 10; i++) { }

while(condition) { }

void loop() { }  // runs forever
```

### H-Bridge (Motor Direction)

```cpp
// Forward
digitalWrite(IN1, HIGH);
digitalWrite(IN2, LOW);
analogWrite(ENA, 150);   // speed via PWM

// Reverse
digitalWrite(IN1, LOW);
digitalWrite(IN2, HIGH);
```

### Servo Motor

Pulse width controls angle (not duty cycle percentage):
```cpp
#include <Servo.h>
Servo myServo;
myServo.attach(9);
myServo.write(90);  // 0 to 180 degrees
```

Manually:
```
1000 µs pulse → 0°
1500 µs pulse → 90°
2000 µs pulse → 180°
```

### Serial Debug

```cpp
Serial.begin(9600);
Serial.print("Sensor: ");
Serial.println(value);
```

### Shift Registers (Expanding I/O)

**Shift out (Arduino → 8 outputs via 3 pins):**
```cpp
digitalWrite(latchPin, LOW);
shiftOut(dataPin, clockPin, MSBFIRST, B10101010);
digitalWrite(latchPin, HIGH);
```

**Shift in (8 inputs → Arduino via 3 pins):**
```cpp
byte incoming = shiftIn(dataPin, clockPin, MSBFIRST);
```

### Keypad Scanning (Matrix Input)

```cpp
for(int col = 0; col < 4; col++) {
    setColumnLow(col);
    for(int row = 0; row < 4; row++) {
        if(readRow(row) == LOW) {
            // key at [row][col] pressed
        }
    }
}
```

4×4 keypad uses 8 pins instead of 16.

### Libraries

```cpp
#include <Wire.h>      // I2C
#include <SPI.h>       // SPI
#include <Servo.h>     // Servo motors
#include <LiquidCrystal.h>  // LCD
```

Libraries abstract hardware complexity into simple function calls.

### Functions

```cpp
void moveForward() {
    digitalWrite(IN1, HIGH);
    digitalWrite(IN2, LOW);
}

int readDistance() {
    return analogRead(A0);
}
```

Small, focused functions = clean, maintainable code.

---

## 10. Sensors

Sensors convert physical quantities → electrical signals → digital values.

### Infrared (IR)

Emits IR light, measures reflection. Output: digital (object yes/no) or analog (distance approximation).

```cpp
int state = digitalRead(irPin);
if(state == LOW) { /* object detected */ }
```

Uses: obstacle avoidance, line following, wheel speed (encoder).

### Ultrasonic (HC-SR04)

Sound pulse → bounces off object → measures return time.

```
distance = (duration × 0.034) / 2   [cm]
```

```cpp
digitalWrite(trigPin, HIGH);
delayMicroseconds(10);
digitalWrite(trigPin, LOW);
long duration = pulseIn(echoPin, HIGH);
int distance = duration * 0.034 / 2;
```

Range: ~2 cm to 400 cm. Better than IR for distance measurement.

### Temperature — DHT11 / DHT22

```cpp
#include <DHT.h>
DHT dht(pin, DHT22);
float temp = dht.readTemperature();
float humidity = dht.readHumidity();
```

DHT22 more accurate (±0.5°C). DHT11 ±2°C.

### Temperature — LM35

Analog output: 10 mV/°C.
```cpp
int raw = analogRead(A0);
float voltage = raw * (5.0 / 1023.0);
float temp = voltage * 100;
```

### Light — LDR (Photoresistor)

Resistance decreases with light. Use with voltage divider → `analogRead`.

```cpp
int light = analogRead(A0);  // dark=high, bright=low
```

Uses: automatic lighting, solar tracking.

### IMU (MPU-6050)

Gyroscope + accelerometer on one chip. I2C interface.
```cpp
#include <MPU6050.h>
MPU6050 mpu;
mpu.getMotion6(&ax, &ay, &az, &gx, &gy, &gz);
```

Uses: robot balance, turn detection, tilt sensing.

### Magnetic — Hall Effect

Detects magnetic fields. Digital output (field yes/no) or analog (field strength).
Uses: wheel encoders with magnets, door sensors, current sensing.

### Flex Sensor

Resistance changes with bend angle. Use voltage divider → analogRead.
Uses: wearables, hand gesture control.

### Gas Sensors (MQ series)

MQ-2 (LPG/smoke), MQ-7 (CO), MQ-135 (air quality). Analog output.
```cpp
int gas = analogRead(A0);  // higher = more gas
```

Warm-up time required (20–60 seconds).

### Soil Moisture

```cpp
int moisture = analogRead(A0);  // dry=high, wet=low
```

Uses: plant watering automation.

### Color Sensor (TCS3200)

Detects RGB values of surface. Uses photodiodes with filters.
Uses: sorting robots, line following on colored lines.

### PIR (Passive Infrared)

Detects heat movement. Digital output.
```cpp
if(digitalRead(pirPin) == HIGH) { /* motion detected */ }
```

Uses: security systems, automatic lights.

### Encoder (Rotary / Quadrature)

Counts pulses to measure rotation. Quadrature encoders also detect direction.
```cpp
// Count pulses with interrupt
attachInterrupt(digitalPinToInterrupt(encPin), countPulse, RISING);
```

Uses: precise motor control, odometry.

---

## 11. Displays & Human Interface

### LCD (16×2 — HD44780)

Text-only, 16 characters × 2 rows. Uses parallel (8-bit) or serial (4-bit) mode.

```cpp
#include <LiquidCrystal.h>
LiquidCrystal lcd(rs, en, d4, d5, d6, d7);
lcd.begin(16, 2);
lcd.setCursor(0, 0);
lcd.print("Hello World");
lcd.clear();
lcd.setCursor(0, 1);
lcd.print("Row 2");
```

I2C variant needs only 2 wires (SDA, SCL):
```cpp
#include <LiquidCrystal_I2C.h>
LiquidCrystal_I2C lcd(0x27, 16, 2);
lcd.init();
lcd.backlight();
lcd.print("Hello");
```

**Reading from LCD:** LCD is write-only in typical use. To "read" displayed data, track it in a variable in your code — you don't read back from the LCD hardware.

Timing matters: LCD needs microsecond delays between commands.

### OLED (SSD1306 — 128×64)

Monochrome, crisp, low power. I2C or SPI. Supports graphics.

```cpp
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
Adafruit_SSD1306 display(128, 64, &Wire, -1);
display.begin(SSD1306_SWITCHCAPVCC, 0x3C);
display.clearDisplay();
display.setTextSize(1);
display.setTextColor(WHITE);
display.setCursor(0, 0);
display.print("Sensor: ");
display.println(value);
display.display();  // push buffer to screen
```

### TFT Display (ILI9341 — 320×240, Full Color)

Full color RGB, touch-capable versions available. SPI interface.

```cpp
#include <Adafruit_GFX.h>
#include <Adafruit_ILI9341.h>

#define TFT_CS  10
#define TFT_DC   9
#define TFT_RST  8

Adafruit_ILI9341 tft(TFT_CS, TFT_DC, TFT_RST);

void setup() {
    tft.begin();
    tft.setRotation(1);           // landscape
    tft.fillScreen(ILI9341_BLACK);
}
```

**Drawing shapes:**
```cpp
tft.drawRect(10, 10, 100, 50, ILI9341_WHITE);
tft.fillRect(10, 10, 100, 50, ILI9341_BLUE);
tft.drawCircle(60, 80, 20, ILI9341_RED);
tft.fillCircle(60, 80, 20, ILI9341_GREEN);
tft.drawLine(0, 0, 100, 100, ILI9341_YELLOW);
tft.drawTriangle(10,100, 50,20, 90,100, ILI9341_CYAN);
```

**Drawing text:**
```cpp
tft.setCursor(20, 20);
tft.setTextColor(ILI9341_GREEN);
tft.setTextSize(2);               // 1=6px, 2=12px, 3=18px
tft.print("Robot Ready");

// Overwrite without flicker: draw black rect first
tft.fillRect(20, 20, 120, 20, ILI9341_BLACK);
tft.setCursor(20, 20);
tft.print(newValue);
```

**Common colors:**
```cpp
ILI9341_BLACK   ILI9341_WHITE   ILI9341_RED
ILI9341_GREEN   ILI9341_BLUE    ILI9341_YELLOW
ILI9341_CYAN    ILI9341_MAGENTA ILI9341_ORANGE
```

**Custom color (RGB565):**
```cpp
uint16_t myColor = tft.color565(255, 128, 0);  // orange
```

### Touchscreen (XPT2046 resistive)

Usually paired with TFT. Resistive touch: pressure-based.

```cpp
#include <XPT2046_Touchscreen.h>
XPT2046_Touchscreen ts(TS_CS);
ts.begin();

TS_Point p = ts.getPoint();
if(ts.touched()) {
    int x = map(p.x, 200, 3700, 0, 320);  // calibrate
    int y = map(p.y, 200, 3700, 0, 240);

    // Check if touch is inside button area
    if(x > 10 && x < 110 && y > 10 && y < 60) {
        // button pressed
    }
}
```

**Calibration:** raw touch values (0–4095) need mapping to screen pixels. Values vary per module — run a calibration sketch first.

**Building on-screen buttons:**
```cpp
void drawButton(int x, int y, int w, int h, String label, uint16_t color) {
    tft.fillRect(x, y, w, h, color);
    tft.drawRect(x, y, w, h, ILI9341_WHITE);
    tft.setCursor(x + 10, y + 10);
    tft.setTextColor(ILI9341_WHITE);
    tft.print(label);
}

bool buttonPressed(TS_Point p, int x, int y, int w, int h) {
    int tx = map(p.x, 200, 3700, 0, 320);
    int ty = map(p.y, 200, 3700, 0, 240);
    return (tx > x && tx < x+w && ty > y && ty < y+h);
}
```

**Capacitive touch** (FT6206, GT911): more sensitive, supports multi-touch, different library.

### 7-Segment Display

Shows digits 0–9 and some letters. Each segment = one LED.
Use shift register (74HC595) to drive multiple digits with few pins.

### TM1638 Module

Combines 8×7-segment displays + 8 LEDs + 8 buttons over 3 wires. Useful for robot control panels and live telemetry.

---

## 12. Actuators & Output Devices

Actuators convert electrical signals → physical movement or output.

### DC Motor

Continuous rotation. Speed via PWM, direction via H-bridge.

```cpp
analogWrite(ENA, speed);   // 0–255
digitalWrite(IN1, HIGH);
digitalWrite(IN2, LOW);
```

### Servo Motor

Precise angle control (0–180°). Position via pulse width.

```cpp
myServo.write(90);  // 90 degrees
```

Continuous-rotation servos: modified for continuous spin with speed control.

### Stepper Motor

Rotates in fixed steps (e.g., 1.8°/step = 200 steps/revolution). No feedback needed for position.

```cpp
#include <Stepper.h>
Stepper stepper(200, IN1, IN2, IN3, IN4);
stepper.setSpeed(60);  // RPM
stepper.step(200);     // one full revolution
```

Uses: 3D printers, CNC, precise positioning.

### Brushless DC Motor (BLDC)

Three-phase, high efficiency. Needs ESC (Electronic Speed Controller).
```cpp
myESC.writeMicroseconds(1500);  // 1000=stop, 2000=full
```

Uses: drones, electric vehicles, cooling fans.

### Relay

Electronically-controlled switch. Controls high-voltage/high-current loads.
```cpp
digitalWrite(relayPin, HIGH);  // switch closes
```

Uses: controlling mains appliances from MCU.

### Solenoid

Electromagnetic linear actuator. Plunger extends/retracts.
Uses: locks, valves, printers.

### Piezo Buzzer

Converts voltage → sound. Can be tone-controlled.
```cpp
tone(buzzerPin, 1000);     // 1kHz tone
noTone(buzzerPin);
```

### Speaker + Amplifier

Full audio playback. Use DAC or PWM + RC filter → amplifier IC (LM386).

### LED Strip (WS2812B / NeoPixel)

Addressable RGB LEDs. Each LED controllable independently over a single wire.
```cpp
#include <Adafruit_NeoPixel.h>
strip.setPixelColor(0, strip.Color(255, 0, 0));  // red
strip.show();
```

### MOSFET / Transistor Driver

When load current exceeds MCU pin limit (> 40mA), use a transistor/MOSFET as a switch.

---

## 13. Robot Systems

### 2WD Robot Architecture

```
Sensors → MCU → Motor Driver → Motors → Wheels
              ↕
         Display / Interface
```

Components: 2 DC motors, H-bridge driver (L298N/L293D), chassis, battery, Arduino, sensors.

### Motor Driver (L298N)

Controls 2 motors independently.

```cpp
// Motor A forward at half speed
digitalWrite(IN1, HIGH); digitalWrite(IN2, LOW);
analogWrite(ENA, 128);

// Motor B reverse
digitalWrite(IN3, LOW); digitalWrite(IN4, HIGH);
analogWrite(ENB, 128);
```

### Common Motion Patterns

```cpp
void forward()  { /* both motors same direction */ }
void backward() { /* both motors reversed */ }
void turnLeft() { /* left motor slower or reversed */ }
void turnRight(){ /* right motor slower or reversed */ }
void stop()     { analogWrite(ENA, 0); analogWrite(ENB, 0); }
```

### Motor Imperfections

Real motors are never perfectly matched:
- Different internal resistance → different speed at same voltage
- Wheel diameter variation → distance error after long travel
- Battery voltage drop → speed decreases over time
- Surface friction → affects traction

**Fix:** closed-loop control using encoders.

### Closed-Loop Control (PID)

Measures actual output and adjusts to match target.

```
Error = Target − Actual
Output = Kp×Error + Ki×∫Error + Kd×dError/dt
```

Example: keep robot straight using wheel encoder feedback.

### State Machine

Organizes robot behavior into clear states:

```
IDLE → EXPLORE → AVOID_OBSTACLE → RETURN_HOME
```

Each state runs specific code; transitions depend on sensor input.

```cpp
enum State { IDLE, FORWARD, AVOID, STOPPED };
State currentState = IDLE;

void loop() {
    switch(currentState) {
        case IDLE:    /* wait for start */ break;
        case FORWARD: moveForward(); checkObstacle(); break;
        case AVOID:   turnRight(); currentState = FORWARD; break;
    }
}
```

### Odometry

Track position using encoder pulses:
```
distance = (pulses / pulses_per_rev) × wheel_circumference
```

Accumulate over time → know where robot is without GPS.

---

## 14. Mental Model

```
Analog (continuous) world
        ↓
Sensors convert to electrical signals
        ↓
ADC converts analog → digital numbers
        ↓
MCU/MPU processes (logic, math, decisions)
        ↓
DAC or PWM converts digital → analog signals
        ↓
Actuators convert electrical → physical action
        ↓
Physical (continuous) world
```

**Hierarchy of abstraction:**
```
Transistors
    → Logic Gates
        → Flip-flops / Latches
            → Registers / Counters
                → ALU + Control Unit
                    → CPU / MCU
                        → Firmware / OS
                            → Application
```

**Everything is 0 and 1 — but implemented with analog physics.**

A clock tick is the heartbeat. Every operation — instruction fetch, delay, communication baud rate — is derived from it.

When something doesn't work: check power, check clock, check pin config (analog vs digital, input vs output, pull-up), check timing, check bus protocol.

---

## 15. Applications

> Topic titles only — each represents a real project or system.

- LED blink and patterns
- PWM-controlled brightness dimmer
- Button debouncing with interrupts
- Motor speed control with potentiometer
- H-bridge direction + speed robot
- Servo arm / pan-tilt mechanism
- Servo-controlled door lock
- 7-segment countdown timer
- LCD sensor dashboard
- OLED real-time data display
- TFT color graphical interface
- Touchscreen robot control panel
- UART data logger to PC
- I2C sensor network
- SPI shift-register LED matrix
- 4×4 matrix keypad input system
- TM1638 telemetry panel
- Temperature monitor + fan control
- IR proximity obstacle avoidance
- Ultrasonic parking sensor
- Line-following robot
- Maze-solving robot
- 2WD robot with encoder odometry
- PID motor speed controller
- IMU-based balance bot
- Light-tracking solar panel
- Soil moisture automatic irrigation
- Gas leak alarm system
- Motion-activated security light
- Color-sorting conveyor robot
- Stepper-driven CNC plotter
- Drone ESC control via PWM
- Audio frequency generator
- WS2812B LED light show
- EEPROM data logging
- Watchdog-protected reliable firmware
- State machine behavior controller
- Wireless robot via ESP32 Wi-Fi
- BLE-controlled device (nRF52 / ESP32)
- Raspberry Pi + Arduino co-processor
