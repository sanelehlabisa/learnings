# Mechatronics & Robotics - Complete Reference
> Mechanics + Electronics + Control = Machines That Think

---

## Table of Contents
1. [Machines & Mechanical Advantage](#1-machines--mechanical-advantage)
2. [Gears & Power Transmission](#2-gears--power-transmission)
3. [Linear Motion Systems](#3-linear-motion-systems)
4. [Motors](#4-motors)
5. [Motor Control & Power Electronics](#5-motor-control--power-electronics)
6. [Feedback & Closed-Loop Control](#6-feedback--closed-loop-control)
7. [Position & Motion Sensors](#7-position--motion-sensors)
8. [Fluid Power - Pneumatics & Hydraulics](#8-fluid-power--pneumatics--hydraulics)
9. [Robot Arm Design](#9-robot-arm-design)
10. [Precision Drive Systems](#10-precision-drive-systems)
11. [Safety Systems](#11-safety-systems)
12. [Mental Model](#12-mental-model)
13. [Applications](#13-applications)

---

## 1. Machines & Mechanical Advantage

### What a Machine Does

A machine converts energy into useful motion or force - changing magnitude, direction, or type.

```
Motor → Gearbox → Wheels → Movement
Hydraulic pump → Cylinder → Linear force
```

### The Six Classical Machines

| Machine | Converts | Example |
|---------|----------|---------|
| Lever | Torque, direction | Crowbar, robot arm |
| Wheel & axle | Torque, speed | Steering wheel, winch |
| Pulley | Force direction, MA | Crane, cable robot |
| Inclined plane | Force magnitude | Ramp, wedge |
| Wedge | Linear → lateral force | Knife, chisel, axe |
| Screw | Rotation → linear | Bolt, jack, lead screw |

### Mechanical Advantage (MA)

```
MA = Output Force / Input Force
```

MA > 1 → force multiplied, speed reduced.
MA < 1 → speed multiplied, force reduced.

**The trade-off is universal and unavoidable:**
```
Force ↑  →  Speed ↓
Speed ↑  →  Force ↓
Power = Force × Speed = constant (ideal machine)
```

Real machines lose some power to friction - efficiency < 100%.

```
Efficiency = (Power_out / Power_in) × 100%
```

### Torque

Torque is a rotational force - the tendency to cause rotation.

```
Torque (τ) = Force × Radius    [N·m]
```

A small force at a large radius = large torque. This is a lever acting on a shaft.

### Levers

Three classes based on fulcrum, load, and effort positions:

| Class | Fulcrum | Example | MA |
|-------|---------|---------|-----|
| 1st | Between effort and load | Seesaw, pliers | Can be >1 or <1 |
| 2nd | Load between fulcrum and effort | Wheelbarrow | Always >1 |
| 3rd | Effort between fulcrum and load | Forearm, tweezers | Always <1 (speed gain) |

Robot arms use 3rd-class lever geometry - motors produce fast, precise movement at the cost of force.

### Pulleys

Single fixed pulley: changes force direction only (MA=1).
Block and tackle (multiple pulleys): MA = number of rope segments supporting load.

Used in: cable-driven robots, counterbalance systems, and lifting mechanisms.

---

## 2. Gears & Power Transmission

### Gear Basics

Gears transfer rotational motion between shafts. Meshing gears rotate in opposite directions - add an idler gear to reverse direction without changing the ratio.

```
Gear Ratio = Teeth_driven / Teeth_driver = Speed_in / Speed_out
```

| Driver → Driven | Torque | Speed |
|----------------|--------|-------|
| Small → Large | Increases | Decreases |
| Large → Small | Decreases | Increases |

Example: 10-tooth driving 50-tooth → ratio 5:1 → 5× torque, 1/5 speed.

### Compound Gear Trains

Multiple gear stages in series - ratios multiply.

```
Stage 1: 5:1
Stage 2: 4:1
Total: 20:1  →  20× torque, 1/20 speed
```

Used when a small motor must drive a heavy load slowly and precisely.

### Gear Types

| Type | Use | Notes |
|------|-----|-------|
| Spur | Simple parallel shafts | Cheap, slightly noisy |
| Helical | Smoother than spur | Angled teeth, axial force |
| Bevel | Right-angle shafts | Cars, hand drills |
| Worm | High reduction, perpendicular | Self-locking, low efficiency |
| Rack & Pinion | Rotation → linear | CNC, steering |
| Planetary | Compact, high torque | Gearboxes, power tools |

**Worm gears** are self-locking - load cannot back-drive the motor. Useful for holding a position without power (robot joints, lifts). Low efficiency (~50%).

**Planetary gears** distribute load across multiple planet gears - high torque density, concentric shafts. Used in virtually all electric motors with built-in gearboxes.

### Backlash

The small clearance between meshing gear teeth. When the motor reverses direction, the output doesn't move until the gap closes.

Effects: positioning error, vibration, reduced precision, especially bad in robot arms and CNC.

**Reducing backlash:**
- Spring-loaded anti-backlash gears (dual-gear with spring preload)
- Tighter gear spacing (increases wear)
- Belt/cable drives (zero backlash)
- Harmonic drives (near-zero backlash)
- Software compensation (measure and subtract known error)

### Belt & Chain Drives

An alternative to gears for transmitting power over a distance.

| Type | Backlash | Slip | Use |
|------|----------|------|-----|
| Timing belt | None | None | 3D printers, CNC |
| V-belt | None | Possible | Power tools |
| Chain | Minimal | None | Bikes, conveyors |

Timing belts are the most common in robotics - precise, lightweight, no lubrication.

---

## 3. Linear Motion Systems

### Lead Screw

Converts rotation to linear motion. Pitch = distance moved per revolution.

```
Linear travel = rotations × pitch
Force = Torque / (pitch / 2π) × efficiency
```

Smaller pitch → more force, slower travel, better precision.

Self-locking when pitch angle < friction angle - holds position without power.

### Ball Screw

Lead screw with recirculating ball bearings between screw and nut. Balls roll instead of slide.

| | Lead Screw | Ball Screw |
|--|---|---|
| Friction | High (sliding) | Very low (rolling) |
| Efficiency | 30–50% | 90%+ |
| Backdrivable | Often no | Yes |
| Cost | Low | High |
| Use | Low speed, position hold | CNC, precision robots |

Used in: CNC machines, 3D printers (Z-axis on some), industrial robots, machine tools.

### Linear Actuators

Convert rotation → linear push/pull. Types:

| Type | Drive | Force | Speed |
|------|-------|-------|-------|
| Lead screw actuator | Motor + screw | High | Low |
| Ball screw actuator | Motor + ball screw | High | Medium |
| Rack & pinion | Motor + gear | Medium | High |
| Belt drive | Motor + belt | Low–medium | High |
| Hydraulic cylinder | Fluid pressure | Very high | Variable |
| Pneumatic cylinder | Air pressure | Medium | Fast |

### Wedge

Converts linear motion into lateral (perpendicular) force.

```
MA = 1 / (2 × tan(wedge angle))
```

Shallow wedge → higher MA, more force for same input. Used in clamping, splitting, adjusting.

---

## 4. Motors

### DC Brushed Motor

The most common and simplest. Brushes and the commutator switch the current direction as the shaft rotates.

**Key relationships:**
```
Torque ∝ Current
Speed ∝ Voltage
Back EMF ∝ Speed
```

At stall (zero speed): max current, max torque, zero back EMF.
At no load: max speed, min current, back EMF ≈ supply voltage.

**Back EMF** is the voltage generated by the spinning motor acting as a generator. It limits current draw as speed increases. Useful for speed estimation and sensorless control.

Limitations: brushes wear, commutator arcs, speed limit ~10,000 RPM in typical motors.

### DC Brushless Motor (BLDC)

No brushes - electronic commutation replaces mechanical switching.

```
Stator: fixed coils
Rotor: permanent magnets
```

Phases (usually 3) are switched by an external controller. Requires knowing rotor position - Hall sensors or back EMF (sensorless).

| vs Brushed | Difference |
|-----------|-----------|
| Lifespan | Much longer (no brush wear) |
| Efficiency | Higher |
| Speed | Higher possible |
| Control | More complex (needs ESC or driver) |
| Cost | Higher |

Uses: drones (high RPM), electric vehicles, cooling fans, power tools, CNC spindles.

### Stepper Motor

Moves in discrete angular steps - precise open-loop position control without feedback.

```
Step angle (typical) = 1.8° → 200 steps/revolution
Microstepping: 1/8, 1/16, 1/32 → finer resolution
```

Operation: energize coils in sequence → rotor snaps to each position.

| Bipolar | Unipolar |
|---------|---------|
| 4 wires | 5 or 6 wires |
| Higher torque | Simpler driver |
| Needs H-bridge per phase | Can use simpler transistors |

**Holding torque:** stepper holds position when energized - no external brake needed.

**Step skipping:** if torque demand exceeds motor rating, steps are missed silently. No error detection without encoder. Always size with margin.

### Servo Motor

Closed-loop position control. Can be built from any motor type + encoder + controller.

RC servo: small package, DC motor + gearbox + potentiometer + PID circuit. Controlled by PWM pulse width (1–2ms in 20ms frame).

Industrial servo: BLDC or AC motor + high-resolution encoder + external servo drive. Precise, fast, high power.

### AC Induction Motor

Most common industrial motor. Rotating magnetic field in stator induces current in rotor - no electrical connection to rotor.

```
Synchronous speed = 120 × f / poles    [RPM]
Slip = (Sync speed − Actual speed) / Sync speed
```

Slip (~3–5%) is necessary for torque production. Speed is essentially determined by supply frequency.

**Variable Frequency Drive (VFD):** changes supply frequency → controls speed. Most efficient way to run large AC motors at variable speed.

### Synchronous AC Motor

Rotor locks to rotating magnetic field - no slip. Constant speed regardless of load (until stall). Used in precision timing and servo applications.

### Motor Selection Criteria

| Parameter | Consideration |
|-----------|-------------|
| Torque (continuous + peak) | Must exceed load at all operating points |
| Speed range | Match to gearbox ratio |
| Supply voltage | Match to available supply |
| Efficiency | Critical for battery applications |
| Holding requirement | Stepper/servo/worm gear |
| Feedback needed | Stepper (open loop) vs servo (closed loop) |
| Environment | IP rating, temperature, vibration |

---

## 5. Motor Control & Power Electronics

### H-Bridge

Four switches (transistors) arranged so current can flow through a motor in either direction.

```
IN1=HIGH, IN2=LOW  →  Forward
IN1=LOW,  IN2=HIGH →  Reverse
IN1=IN2           →  Brake (both low = coast, both high = brake)
```

PWM on enable pin controls speed.

**Never turn on both switches in the same leg simultaneously** - shoot-through: direct short from supply to ground, destroys MOSFETs.

Add dead-time (small delay) between turning one switch off and the other on.

### 3-Phase Bridge (BLDC/AC Motors)

6 switches (3 half-bridges). Switches fired in sequence to create rotating magnetic field.

```
6-step commutation: one pair active at a time
Sinusoidal commutation: smoother, less torque ripple
```

Used in: ESCs (drones), VFDs, servo drives.

### PWM Motor Control

Duty cycle = percentage of time voltage is applied.
```
Average voltage = Duty cycle × Supply voltage
50% PWM on 12V = 6V average → half speed
```

PWM frequency for motors: 10–25kHz (above hearing, below switching losses).

### Back EMF Braking (Dynamic Braking)

Short motor terminals together → motor acts as generator → current flows through resistance → kinetic energy dissipated as heat → fast stop.

**Resistive braking:** external resistor absorbs energy.
**Regenerative braking:** energy returned to power supply or battery. Used in EVs, elevators, industrial drives.

### DC Injection Braking (AC Motors)

Inject DC into AC motor stator after disconnecting AC supply. Creates static magnetic field → rotor experiences braking torque. Fast stop, generates heat.

### Flyback Diode

Every inductive load (motor, relay, solenoid) generates a voltage spike when current is suddenly interrupted (V = L × dI/dt). This spike can destroy driver transistors.

Always place a diode across inductive loads - clamps the spike.

```
Diode cathode → positive supply
Diode anode  → negative supply / load side
```

Schottky diodes preferred for fast switching - lower forward voltage, faster recovery.

---

## 6. Feedback & Closed-Loop Control

### Open Loop vs Closed Loop

| | Open Loop | Closed Loop |
|--|---|---|
| Feedback | None | Yes |
| Error correction | None | Automatic |
| Example | Stepper motor | Servo with encoder |
| Robustness | Low | High |
| Complexity | Low | Higher |

Open loop works only when load and conditions are perfectly predictable.

### PID Controller

The most common closed-loop control algorithm. Calculates corrective output based on error.

```
Error = Target − Actual

Output = Kp×Error  +  Ki×∫Error dt  +  Kd×dError/dt

Kp → Proportional: immediate response to error
Ki → Integral:     eliminates steady-state error (accumulated error)
Kd → Derivative:   dampens overshoot (rate of change)
```

**Tuning:**

| Effect | Increase Kp | Increase Ki | Increase Kd |
|--------|------------|-------------|-------------|
| Response | Faster | Slower | Faster |
| Overshoot | More | More | Less |
| Stability | May oscillate | May oscillate | Dampens |

Start with Ki=0, Kd=0 → tune Kp until oscillation → reduce Kp slightly → add Kd to damp → add Ki to remove offset.

### Control Loop Structure

```
Setpoint → [Error] → PID → Motor Driver → Motor → Gearbox → Load
                ↑                                              ↓
                └──────────── Sensor (encoder/resolver) ←─────┘
```

Faster loop = tighter control. Typical loop rates:
- Position: 1–10 kHz
- Velocity: 1–10 kHz
- Current: 10–100 kHz (innermost loop)

### State Machine

Organizes complex system behavior into discrete states with defined transitions.

```
IDLE → START_UP → OPERATING → FAULT → E_STOP
```

Each state: specific allowed actions, specific sensor conditions for transition.
State machines are the foundation of safe robot control software.

### Regenerative Braking

Motor acts as generator during deceleration. Energy flows back to the bus or battery.

```
Motoring:   Power supply → motor → mechanical energy
Generating: Mechanical energy → motor → power supply
```

Requires a drive capable of accepting energy back (4-quadrant drive). Used in EVs, elevators, CNC axes.

---

## 7. Position & Motion Sensors

### Encoder (Rotary)

Converts rotation to electrical pulses. Most common feedback device in robotics.

**Incremental encoder:**
- Outputs pulses per revolution (PPR)
- Needs home/index reference on startup
- Quadrature (A+B channels) gives direction + position

```
Resolution = PPR × 4  (quadrature decoding)
Velocity = pulse_count / time
```

**Absolute encoder:**
- Outputs unique code for every position (no homing needed)
- Gray code prevents multi-bit errors at transitions
- Single-turn or multi-turn

### Resolver

Analog device - measures angle via electromagnetic coupling. Outputs sine and cosine signals.

```
Vsin = V_excitation × sin(θ)
Vcos = V_excitation × cos(θ)
θ = atan2(Vsin, Vcos)
```

Robust, works in extreme temperature/vibration - preferred in aerospace and industrial over encoders. Needs R/D (resolver-to-digital) converter chip.

### Potentiometer (Analog Position)

Simplest position sensor. Resistance varies with angle. Analog output - read with ADC.

```
Position = (V_out / V_supply) × max_angle
```

Low resolution, wears over time. Suitable for RC servos, control panels, coarse position.

### Hall Effect Sensor

Detects magnetic field. Used in:
- BLDC motor commutation (3 sensors, 60° apart → 6 positions per electrical cycle)
- Wheel speed sensing (magnet on rotating part)
- Linear position (field strength vs distance)

Digital (threshold) or analog (field strength) output.

### IMU (Inertial Measurement Unit)

Combines gyroscope + accelerometer (+ sometimes magnetometer).

| Sensor | Measures | Unit |
|--------|---------|------|
| Accelerometer | Linear acceleration | m/s² |
| Gyroscope | Angular velocity | °/s |
| Magnetometer | Magnetic heading | μT |

**Gyroscope drift:** small error accumulates over time → position drifts. Fuse with accelerometer (complementary filter or Kalman filter) to correct.

```
Angle = α × (Angle + gyro×dt) + (1−α) × accel_angle
```

### Limit Switch / End Stop

Simple mechanical or optical switch at travel boundaries. Prevents over-travel. Essential for all CNC axes and robot joints.

Always include in hardware - software limits alone are not sufficient for safety.

### Ultrasonic & IR Distance

See Analog/Digital electronics notes. Used for obstacle detection in mobile robots.

### Load Cell

Strain gauge bridge measures force or weight. Requires instrumentation amplifier (INA128, HX711 for weight scales).

```
Output (mV/V) × excitation voltage = signal
```

Used in: force feedback, grip control, torque measurement.

---

## 8. Fluid Power - Pneumatics & Hydraulics

### Comparison

| | Pneumatics | Hydraulics |
|--|---|---|
| Medium | Compressed air | Oil/fluid |
| Pressure | 5–10 bar | 100–700 bar |
| Force | Low–medium | Very high |
| Speed | Fast | Controllable |
| Compressibility | High (air) | Near-zero (fluid) |
| Cleanliness | Clean | Oil leaks possible |
| Position control | Difficult | Good |
| Use | Grippers, cylinders | Heavy machinery, excavators |

### Pascal's Law

Pressure applied to enclosed fluid transmits equally in all directions.

```
Pressure = Force / Area    [Pa = N/m²]
Force = Pressure × Area
```

Small piston, high pressure → large piston, large force. Hydraulic jack principle.

### Power Cylinder (Actuator)

Converts fluid pressure → linear motion.

```
Force = Pressure × Piston_area
Speed = Flow_rate / Piston_area
```

**Single-acting:** pressure extends, spring retracts. Used for clamping, brakes.
**Double-acting:** pressure both extends and retracts. Full force in both directions. Used for robot arms, CNC axes.

Extension force > retraction force (rod reduces effective area on retraction side).

### Hydraulic Pump

Converts mechanical rotation → fluid flow. Types: gear pump (simple), vane pump (smooth), piston pump (high pressure).

```
Flow rate (L/min) determines speed of actuators
Pressure (bar) determines force
```

### Air Compressor & Tank

Compressor converts motor rotation → compressed air. Tank stores energy and smooths demand spikes.

```
Pressure drops as air is consumed
Tank acts as a capacitor (stores energy, buffers supply)
```

Pressure relief valve essential - prevents over-pressurization.

### Directional Control Valves

Switch fluid path to control actuator direction. Described by ports and positions:

- 3/2 valve: 3 ports, 2 positions → single-acting cylinder control
- 5/2 valve: 5 ports, 2 positions → double-acting cylinder control
- 4/3 valve: 4 ports, 3 positions (+ blocked center) → double-acting with hold

Actuated by solenoid, manual, or pilot pressure.

### Flow Control Valves

Restrict flow → control actuator speed. One-way flow control (meter-out) most common for smooth cylinder motion.

### Buoyancy (Submarine / Underwater Robots)

```
Buoyant force = Weight of fluid displaced
```

Float: buoyant force > weight. Sink: weight > buoyant force.

Submarines control depth by changing effective density - add/remove water from ballast tanks.

```
Density = Mass / Volume
Lower density → rise
Higher density → sink
```

### Fluid System Safety

Compressed fluids store large amounts of energy - sudden release is dangerous.

- Always depressurize before maintenance
- Use rated components (check pressure ratings)
- Pressure relief valves mandatory
- Secure all fittings - pneumatic hoses whip violently if disconnected under pressure
- Never point cylinders toward people

---

## 9. Robot Arm Design

### Degrees of Freedom (DOF)

Each independent joint = 1 DOF. 6 DOF required for full position + orientation in 3D space.

```
1 DOF: slide along a line
3 DOF: reach any point in 3D space (position only)
6 DOF: reach any point with any orientation
7 DOF: redundant (like human arm) - avoids obstacles
```

### Joint Types

| Joint | Motion | DOF |
|-------|--------|-----|
| Revolute | Rotation | 1 |
| Prismatic | Linear slide | 1 |
| Spherical (ball) | Rotation all axes | 3 |
| Universal | Two rotations | 2 |

Most industrial robot arms: 6 revolute joints.

### Torque Distribution

```
Base joint: supports everything above → highest torque
Elbow joint: supports forearm + end-effector → medium
Wrist joint: supports end-effector only → lowest
```

Rule: motors and gearboxes get larger/stronger toward the base. Moving motors toward the base reduces arm inertia - faster, more precise motion.

### Lever Effect on Joints

```
τ_joint = F_load × L_arm
```

Long arm links dramatically increase required torque. Design strategy:

- Shorter links where possible
- Higher gear ratio at proximal joints
- Counterweights to offset static load
- Move actuators to base, transmit via cables/linkages

### Counterweights & Balance

Adding mass on the opposite side of a joint pivot reduces net torque demand.

```
τ_net = F_load × d_load − F_counterweight × d_counterweight
```

When balanced: motor only overcomes inertia and friction - not gravity. Reduces motor size requirement and power consumption. Used in: industrial arms, camera cranes, humanoid robots.

### End Effectors

The robot's "hand" - interacts with the environment.

| Type | Use |
|------|-----|
| Parallel gripper | Pick and place |
| Three-jaw gripper | Round objects |
| Vacuum cup | Flat surfaces |
| Magnetic gripper | Metal parts |
| Tool changer | Multiple tools |
| Force-controlled hand | Assembly, surgery |

### Forward & Inverse Kinematics

**Forward kinematics:** given joint angles → calculate end-effector position.
**Inverse kinematics:** given desired position → calculate required joint angles.

IK has multiple solutions (like your arm reaching a point with elbow up or down) and singularities (positions where solution breaks down - joints align).

---

## 10. Precision Drive Systems

### Harmonic Drive (Strain Wave Gear)

Three components: wave generator (elliptical bearing), flex spline (thin flexible gear), circular spline (rigid outer gear).

Wave generator deforms flex spline → teeth engage progressively around the oval. Flex spline has 2 fewer teeth than circular spline → every revolution of input = 2 teeth of relative displacement.

```
Gear ratio = Teeth_circular / 2     (typical: 50:1 to 320:1)
```

| Feature | Value |
|---------|-------|
| Backlash | Near zero |
| Ratio range | 50:1 to 320:1 in one stage |
| Efficiency | ~80% |
| Compactness | Concentric, very compact |

Used in: robot arms (all 6-axis industrial robots use them), space mechanisms, medical robots.

### Cycloidal Drive

Eccentric bearing rotates a cycloidal disc against a ring of pins. Multiple pins engaged simultaneously - very high shock resistance.

```
Gear ratio = Number of pins − 1
```

| Feature | Value |
|---------|-------|
| Backlash | Very low |
| Shock resistance | Excellent |
| Efficiency | ~90–95% |
| Cost | High |

Used in: heavy robotics, gearboxes for industrial robots, joint actuators.

### Planetary Gearbox

Sun gear drives planet gears which orbit inside ring gear.

```
Gear ratio = 1 + (Ring teeth / Sun teeth)
```

Multiple planets share load → high torque density. Concentric input/output. Used in: power drills, electric vehicles, robot joints, almost everywhere a compact gearbox is needed.

### Anti-Backlash Gears

Split gear with spring preload between halves → teeth always contact both sides of mating gear.

Eliminates positional deadband. Added friction means slightly higher motor load. Used in: optical systems, precision instruments, CNC axes.

---

## 11. Safety Systems

### Defense in Depth

Never rely on a single safety mechanism. Layer hardware, software, and procedural controls.

```
Layer 1: Physical guards (barriers, interlocks)
Layer 2: Hardware safety circuits (E-stop, safety relay)
Layer 3: Safety-rated software (SIL-rated controller)
Layer 4: Operational procedures
```

### Emergency Stop (E-Stop)

Hardwired, normally-closed circuit. Any E-stop button opened → power removed from drives regardless of software state.

Never implement E-stop in software alone. Use safety relay (e.g., Pilz PNOZ, Schmersal) for certified designs.

### Interlocking

Mechanical or electrical constraint that prevents a dangerous action unless a safe condition is met.

```
Guard door open → drive power disabled
Guard door closed → enables power
```

Logic: condition A must be TRUE before B is allowed. Hardware interlocks are independent of software.

### Limit Switches & End Stops

Define safe travel range for every axis. Hardware limit = physical switch (cuts power). Software limit = controller refuses to command beyond boundary.

Both must exist. Hardware limit is last-resort - software limit prevents reaching it.

### Safe Torque Off (STO)

Modern drives include STO input - removes gate signals from output transistors without removing power from DC bus. Fast, no high-energy switching transients. IEC 61508 / ISO 13849 safety function.

### Risk Assessment

Before deploying any robot system:
1. Identify all hazards (motion, pinch points, electrical, pneumatic)
2. Estimate severity and probability
3. Apply controls to reduce risk to acceptable level
4. Verify and document

Standard: ISO 10218 (industrial robots), ISO 13849 (safety of machinery).

### Collaborative Robots (Cobots)

Designed to work alongside humans. Safety achieved through:
- Force/torque limiting (stops if unexpected contact detected)
- Speed and separation monitoring
- Power and force limiting (low enough to not injure)

Standard: ISO/TS 15066.

---

## 12. Mental Model

### The Mechatronics Stack

```
Physical World (force, motion, fluid, light, temperature)
        ↓
Sensors (encoders, IMU, load cells, proximity)
        ↓
Signal Conditioning (amplify, filter, ADC)
        ↓
Controller (PID, state machine, trajectory planner)
        ↓
Power Electronics (H-bridge, inverter, VFD)
        ↓
Actuators (motors, cylinders, solenoids)
        ↓
Mechanical Transmission (gears, screws, linkages, belts)
        ↓
Physical World responds
```

### Universal Trade-offs

```
Force ↔ Speed          (always, in any transmission)
Precision ↔ Complexity (better accuracy costs more)
Power ↔ Weight         (more capable = heavier)
Speed ↔ Stability      (faster loops = harder to tune)
Open loop ↔ Closed loop (simpler vs robust)
```

### Power Flow Through a Robot

```
Electrical energy
    → Motor (electrical → mechanical)
    → Gearbox (torque × gear ratio, speed ÷ gear ratio)
    → Transmission (belt/screw/linkage)
    → Joint (rotation or linear motion)
    → End effector (interacts with world)
    → (losses: friction, heat, backlash at every stage)
```

### Choosing the Right Motor

```
Need precise position, no feedback?     → Stepper
Need precise position, with feedback?   → Servo (BLDC + encoder)
Need simple speed control, cheap?       → DC brushed + PWM
Need high speed, long life, efficiency? → BLDC
Need very high power, AC supply?        → AC induction + VFD
Need to hold position without power?    → Stepper or worm gear
```

### Choosing the Right Transmission

```
High torque, compact, zero backlash?    → Harmonic drive
High shock load, rugged?               → Cycloidal drive
Long distance, lightweight?            → Belt drive
High force, precise linear?            → Ball screw
Simple, cheap, any ratio?              → Spur/planetary gear
Self-locking, high reduction?          → Worm gear
```

### Debugging a Mechanical/Electrical System

1. Is power reaching every stage? (measure voltage at each point)
2. Is the mechanical load within motor rating? (measure current)
3. Is there backlash or slip causing position error?
4. Is feedback signal clean? (check encoder/resolver with oscilloscope)
5. Are PID gains appropriate? (observe step response - overshoot, oscillation, steady-state error)
6. Are limit switches and safety interlocks functioning?
7. Is thermal management adequate? (motors and drivers heat up under load)

---

## 13. Applications

> Topic titles only.

- Gear ratio calculation for robot drive train
- Compound gear train for high-reduction gearbox
- Anti-backlash gear stage for precision axis
- Lead screw linear actuator with stepper motor
- Ball screw CNC axis with servo motor
- Rack and pinion linear robot axis
- Timing belt drive for 3D printer (X/Y axes)
- DC motor speed control with PWM + H-bridge
- Brushless motor with ESC for drone propulsion
- Stepper motor open-loop positioning system
- Servo motor closed-loop position axis
- AC induction motor with VFD speed control
- Regenerative braking on CNC servo axis
- Dynamic braking resistor for fast motor stop
- PID position controller implementation
- PID velocity controller with encoder feedback
- Cascade control (velocity inside position loop)
- State machine robot behavior controller
- 2-DOF arm forward and inverse kinematics
- 6-DOF industrial arm joint torque sizing
- Harmonic drive robot wrist joint
- Cycloidal drive heavy-lift robot joint
- Pneumatic gripper with 5/2 solenoid valve
- Hydraulic cylinder press with pressure relief
- Pneumatic pick-and-place system
- Submarine buoyancy ballast tank system
- Counterbalanced robot arm (gravity compensation)
- Solenoid-actuated valve control
- Resolver angle measurement with R/D converter
- Absolute encoder homing-free axis
- IMU attitude estimation (complementary filter)
- Hall effect BLDC commutation
- Load cell force feedback gripper
- E-stop hardwired safety relay circuit
- Interlocked safety guard system
- STO (Safe Torque Off) servo drive integration
- Cobot force-limited collaborative workspace
- Animatronic mechanism with spring return
- Air muscle biologically-inspired actuator
- Cable-driven robot arm (reduced arm inertia)
- Wheeled robot with encoder odometry and PID heading
- Arm trajectory planning (joint-space vs Cartesian-space)
- Thermal management for continuous-duty motors
