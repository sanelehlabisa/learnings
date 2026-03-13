# Analog Electronics
> From first principles to real-world circuits

---

## Table of Contents
1. [Electricity Fundamentals](#1-electricity-fundamentals)
2. [Ohm's Law & Power](#2-ohms-law--power)
3. [Resistors & Resistive Circuits](#3-resistors--resistive-circuits)
4. [Capacitors](#4-capacitors)
5. [Inductors & Transformers](#5-inductors--transformers)
6. [DC vs AC](#6-dc-vs-ac)
7. [Diodes](#7-diodes)
8. [Transistors](#8-transistors)
9. [Operational Amplifiers](#9-operational-amplifiers)
10. [Power Supplies & Regulation](#10-power-supplies--regulation)
11. [Filters](#11-filters)
12. [Oscillators & Signal Generation](#12-oscillators--signal-generation)
13. [Measurement & Tools](#13-measurement--tools)
14. [Safety](#14-safety)
15. [Mental Model](#15-mental-model)
16. [Applications](#16-applications)

---

## 1. Electricity Fundamentals

### What Is Electricity

Electricity is energy carried by moving charged particles — primarily **electrons** — through a material.

Atoms have a nucleus (protons, neutrons) surrounded by electrons. In conductors, outer electrons are loosely bound and free to drift. Apply a voltage → electrons drift → current flows.

### Materials by Conductivity

| Type | Behavior | Examples |
|------|----------|---------|
| Conductor | Electrons flow freely | Copper, Gold, Silver, Aluminum |
| Semiconductor | Conductivity controllable by doping or voltage | Silicon, Germanium, GaAs |
| Insulator | Electrons tightly bound, resist flow | Plastic, Rubber, Glass, Ceramic |

Semiconductors are the foundation of all active electronics — transistors, diodes, ICs.

### Core Electrical Quantities

| Quantity | Symbol | Unit | Meaning |
|---------|--------|------|---------|
| Voltage | V | Volt (V) | Energy per unit charge (potential difference) |
| Current | I | Ampere (A) | Charge flow rate (coulombs/second) |
| Resistance | R | Ohm (Ω) | Opposition to current |
| Capacitance | C | Farad (F) | Charge storage capacity |
| Inductance | L | Henry (H) | Magnetic energy storage |
| Power | P | Watt (W) | Energy per second |

### Conventional vs Electron Flow

- **Electron flow:** negative → positive (actual physics)
- **Conventional current:** positive → negative (historical convention, used in all schematics)

Both models give identical circuit results. Schematics use conventional current.

### Batteries & Cell Combinations

| Config | Effect |
|--------|--------|
| Series | Voltages add, same current capacity |
| Parallel | Same voltage, current capacities add |

Example: two 1.5V cells in series = 3V. Two in parallel = 1.5V but double the mAh.

Internal resistance exists in every real battery — at high current draw, terminal voltage sags.

---

## 2. Ohm's Law & Power

### Ohm's Law

```
V = I × R
I = V / R
R = V / I
```

Know any two variables — calculate the third. Applies to resistive (linear) elements.

### Power

```
P = V × I
P = I² × R
P = V² / R
```

Power = energy per second. In resistors, all power becomes heat.

### Energy

```
E = P × t    [Joules = Watts × seconds]
```

Battery capacity: `Energy (Wh) = Voltage (V) × Capacity (Ah)`

### Kirchhoff's Laws

**KVL — Voltage Law:** Sum of all voltages around any closed loop = 0.
```
V_source = V_R1 + V_R2 + V_R3
```

**KCL — Current Law:** Sum of currents entering a node = sum leaving. Charge doesn't accumulate.
```
I_in = I_out1 + I_out2
```

These two laws let you analyze any circuit, no matter how complex.

### Voltage Divider

Two resistors in series split voltage proportionally:
```
V_out = V_in × R2 / (R1 + R2)
```

Used everywhere: bias voltages, sensor reading (with thermistor or LDR replacing one resistor).

### Current Divider

Two resistors in parallel split current inversely to resistance:
```
I1 = I_total × R2 / (R1 + R2)
```

---

## 3. Resistors & Resistive Circuits

### Resistor Purpose

- Limit current
- Set voltage ratios (divider)
- Set amplifier gain
- Pull digital lines to a defined state (pull-up / pull-down)

### Color Code (4-band)

| Band | Meaning |
|------|---------|
| 1st | First digit |
| 2nd | Second digit |
| 3rd | Multiplier (×10ⁿ) |
| 4th | Tolerance (Gold=±5%, Silver=±10%) |

Memory aid: **B**lack **B**rown **R**ed **O**range **Y**ellow **G**reen **B**lue **V**iolet **G**ray **W**hite = 0–9

5-band resistors: first three bands are digits.

### Series & Parallel

**Series:**
```
R_total = R1 + R2 + R3
```
Same current through all. Voltages add.

**Parallel:**
```
1/R_total = 1/R1 + 1/R2 + 1/R3

Two resistors shortcut: R_total = (R1 × R2) / (R1 + R2)
```
Same voltage across all. Currents add. Total resistance always less than the smallest.

### Circuit States

| State | Resistance | Current | Cause |
|-------|-----------|---------|-------|
| Normal | Designed value | Expected | Correct operation |
| Open circuit | ∞ | 0 | Broken wire, blown fuse |
| Short circuit | ~0 | Maximum | Wire across component, damaged part |

Short circuits are destructive — current only limited by source and wire resistance.

### Variable Resistors

**Potentiometer:** three terminals (two ends + wiper). Wiper position sets output voltage. Used for volume, calibration, position sensing.

**Rheostat:** two terminals, variable resistance in series with load. Controls current.

### Resistive Sensors

**Thermistor:** resistance changes with temperature.
- NTC (Negative Temp Coefficient) — resistance drops as temp rises. Most common.
- PTC — resistance rises with temp. Self-resetting fuse behavior.

**LDR (Light Dependent Resistor):** resistance drops with light. Use in voltage divider → light measurement.

Both are passive — use in voltage divider to convert resistance change into voltage change.

---

## 4. Capacitors

### What Capacitors Do

Store electric charge. Block DC, pass AC. Oppose changes in voltage (V cannot change instantly).

```
Q = C × V
```

### Charging & Discharging (RC Circuit)

Charges/discharges exponentially. Time constant:
```
τ = R × C    [seconds]
```

- 1τ → 63% charged
- 5τ → 99% charged (effectively full)

This determines filter cutoff frequencies and timer durations.

### Capacitor Types

| Type | Polarized | Range | Use |
|------|-----------|-------|-----|
| Ceramic | No | pF–μF | Decoupling, high-frequency bypass |
| Electrolytic | Yes | μF–mF | Power supply filtering, large storage |
| Tantalum | Yes | μF | Compact, stable |
| Film | No | nF–μF | Precision, audio |
| Supercapacitor | No | F–kF | Energy backup, burst storage |

**Electrolytic caps must be connected with correct polarity** — reverse voltage destroys them (can explode).

### Series & Parallel

**Parallel** (capacitances add — opposite of resistors):
```
C_total = C1 + C2 + C3
```

**Series** (total less than smallest):
```
1/C_total = 1/C1 + 1/C2
```

### Frequency Behavior

Capacitive impedance:
```
Xc = 1 / (2π × f × C)
```

- DC (f=0): Xc = ∞ → blocks completely
- High frequency: Xc → 0 → passes freely

This is the basis of all RC filters and AC coupling.

### Common Uses

- Power supply filtering (smooth ripple after rectifier)
- Decoupling (local energy reservoir next to IC power pins)
- RC timing circuits
- AC coupling (pass signal, block DC offset)
- Phase shifting

---

## 5. Inductors & Transformers

### What Inductors Do

Store energy in a magnetic field. Oppose changes in current (I cannot change instantly).

```
V = L × dI/dt
```

Inductive impedance:
```
Xl = 2π × f × L
```

- DC (f=0): Xl = 0 → acts as short circuit (wire)
- High frequency: Xl → large → blocks AC

Opposite behavior to capacitors — inductors block high frequencies.

### RL Time Constant

```
τ = L / R
```

### Inductor Types

| Type | Use |
|------|-----|
| Air core | RF, high frequency |
| Ferrite core | Switching supplies, EMI filters |
| Toroidal | Low EMI radiation, power inductors |
| Choke | Block AC noise on DC power lines |

### Transformers

Two inductors magnetically coupled. Transfer AC energy while changing voltage level.

```
V1/V2 = N1/N2        (turns ratio sets voltage)
I1/I2 = N2/N1        (current inverts — power is conserved)
P_in ≈ P_out         (ideal transformer, no losses)
```

- **Step-up:** N2 > N1 → higher voltage, lower current
- **Step-down:** N2 < N1 → lower voltage, higher current

Real transformers have core losses and winding resistance — efficiency typically 95–99%.

Used in: AC power supplies, audio isolation, impedance matching, switching converters.

---

## 6. DC vs AC

### Direct Current (DC)

Voltage constant, electrons flow one direction. Sources: batteries, regulated supplies, solar cells.
Used in: all digital circuits, microcontrollers, sensors.

### Alternating Current (AC)

Voltage oscillates sinusoidally:
```
v(t) = Vpeak × sin(2π × f × t)
```

| Parameter | Value |
|-----------|-------|
| Frequency | 50 Hz (Europe/Africa/Asia), 60 Hz (USA) |
| Mains voltage | 230 Vrms (EU/ZA), 120 Vrms (USA) |

### AC Measurements

| Measure | Meaning | Formula |
|---------|---------|---------|
| Peak (Vpeak) | Maximum value | — |
| Peak-to-peak (Vpp) | Total swing | 2 × Vpeak |
| RMS | Equivalent DC heating effect | Vpeak / √2 ≈ 0.707 × Vpeak |

Mains "230V" is RMS — actual peak is ~325V.

### Frequency & Period

```
f = 1/T        T = 1/f
```

50 Hz → T = 20 ms per cycle.

### Phase

Two AC signals offset in time — described in degrees (0°–360°). Capacitors cause current to lead voltage by 90°. Inductors cause current to lag voltage by 90°. Phase matters in filter design and power factor.

### AC + DC Together

A DC offset can sit on top of an AC signal. Coupling capacitors remove the DC component (AC coupling). Useful in audio and sensor signal chains.

---

## 7. Diodes

### What a Diode Does

Allows current in one direction only. Built from a P-N semiconductor junction.

- **Forward biased** (anode +, cathode −): conducts. Voltage drop ≈ 0.6–0.7V (silicon), ≈ 0.3V (Schottky).
- **Reverse biased** (anode −, cathode +): blocks. Tiny leakage only.

### Diode Types

| Type | Key Feature | Use |
|------|------------|-----|
| Rectifier (1N4007) | General purpose | AC → DC conversion |
| Schottky (1N5819) | Low drop (~0.3V), fast switching | Efficiency, RF |
| Zener | Defined reverse breakdown voltage | Voltage reference / shunt regulator |
| LED | Emits light when forward biased | Indicators, displays |
| Photodiode | Light → current | Light sensing |
| TVS | Fast clamping, overvoltage protection | ESD, surge protection |
| Varactor | Capacitance varies with reverse voltage | RF tuning |

### LED Current Limiting

Always use a series resistor:
```
R = (V_supply − V_forward) / I_desired

Example: 5V supply, LED Vf = 2V, I = 20mA
R = (5 − 2) / 0.020 = 150 Ω
```

Typical LED forward voltages: Red/Yellow ≈ 1.8–2.2V, Green/Blue ≈ 2.8–3.5V.

### Zener Diode

Conducts in reverse at a defined breakdown voltage (Vz). Voltage across it stays fixed regardless of current variation (within limits). Simple voltage reference or shunt regulator.

### Rectifier Circuits

**Half-wave:** one diode, passes one AC half-cycle. Output is pulsating DC.

**Full-wave bridge:** four diodes arranged so both AC half-cycles produce positive output.

```
AC in → Bridge rectifier → Pulsating DC → Filter cap → Smoother DC → Regulator → Clean DC
```

Ripple voltage on filter cap: `ΔV ≈ I_load / (f × C)`

---

## 8. Transistors

Transistors are the fundamental active component. Every analog and digital circuit reduces to transistors + passives.

### BJT (Bipolar Junction Transistor)

Three terminals: **Base (B), Collector (C), Emitter (E)**.

Types: **NPN** (more common) and **PNP**.

**NPN operating regions:**

| Region | Condition | Use |
|--------|-----------|-----|
| Cutoff | Ib = 0 | Switch OFF |
| Active | Ib controlled | Amplifier |
| Saturation | Ib large | Switch ON (fully on) |

Current relationship:
```
Ic = hFE × Ib      (hFE = current gain, typically 100–500)
```

Small base current controls large collector current.

**As a switch:**
```
Rb = (V_signal − 0.7) / Ib_required
```
Drive base hard into saturation to turn fully on. Used when load needs more current than a logic pin can supply.

**As an amplifier:**
Bias base to place transistor in active region (mid-supply). AC signal at base → amplified AC at collector.

Common configurations:

| Config | Gain | Input/Output | Use |
|--------|------|-------------|-----|
| Common Emitter | High voltage gain, inverted | Base/Collector | General amplifier |
| Common Collector | Unity voltage gain, high current | Base/Emitter | Buffer (emitter follower) |
| Common Base | High frequency, no current gain | Emitter/Collector | RF amplifier |

### MOSFET

Three terminals: **Gate (G), Drain (D), Source (S)**.

Voltage-controlled — gate draws virtually no current (unlike BJT which needs base current).

**N-channel enhancement MOSFET (most common):**
- Gate > Vgs(th) → channel opens → current flows Drain to Source
- Gate = 0V → fully off

```
Rds_on typically milliohms when fully on — very efficient switch
```

**P-channel:** complementary to N-channel. Gate LOW turns it on. Used for high-side switching.

### BJT vs MOSFET

| | BJT | MOSFET |
|--|---|---|
| Control | Base current | Gate voltage |
| Drive current needed | Yes | Nearly zero |
| Switching speed | Moderate | Fast |
| On resistance | Vce_sat (~0.2V) | Rds_on (milliohms) |
| Best for | Audio, low-power switching | Power switching, digital |

### Protection

Always add:
- **Base resistor** on BJT — limits base current
- **Gate resistor** on MOSFET — dampens oscillation (10–100Ω)
- **Flyback diode** across inductive loads (motors, relays) — clamps voltage spike when current interrupted

---

## 9. Operational Amplifiers

### What an Op-Amp Does

Amplifies the voltage difference between two inputs with very high gain.

```
V_out = A × (V+ − V−)    (open-loop gain A ≈ 100,000+)
```

Open-loop gain is too high for direct use. Feedback resistors set precise, stable gain.

Two inputs: **non-inverting (+)** and **inverting (−)**.

### Ideal Op-Amp Rules (for circuit analysis)

1. Infinite input impedance — draws no current from inputs
2. Zero output impedance — drives any load
3. Virtual short: with negative feedback, V+ ≈ V−

### Common Configurations

**Inverting amplifier:**
```
Gain = −Rf / Rin
V_out = −(Rf/Rin) × V_in
```
Output polarity flipped. Gain set purely by resistor ratio.

**Non-inverting amplifier:**
```
Gain = 1 + Rf/Rin
V_out = (1 + Rf/Rin) × V_in
```
Output same polarity. Minimum gain = 1.

**Voltage follower (buffer):**
```
Gain = 1    (Rf = 0, no Rin)
V_out = V_in
```
High input impedance → low output impedance. Isolates stages. No loading effect.

**Summing amplifier:**
```
V_out = −Rf × (V1/R1 + V2/R2 + V3/R3)
```
Mixes signals. Used in audio mixers, DAC circuits.

**Difference amplifier:**
```
V_out = (Rf/Rin) × (V+ − V−)
```
Rejects common-mode noise. Used in sensor interfaces (strain gauge, current sense).

**Comparator:**
Open-loop — no feedback. Output slams HIGH or LOW.
```
V+ > V−  → V_out = V_supply (HIGH)
V+ < V−  → V_out = GND (LOW)
```
Converts analog threshold to digital decision.

**Comparator with hysteresis (Schmitt trigger):**
Positive feedback adds deadband — prevents output chattering near threshold. Used on noisy signals.

### Practical Limits

| Parameter | Meaning |
|-----------|---------|
| Rail-to-rail output | Output swings to supply rails |
| Slew rate (V/μs) | Max rate output can change — limits high-frequency performance |
| GBW (Gain-Bandwidth Product) | Gain × bandwidth = constant. Higher gain = lower bandwidth |
| Input offset voltage | Small internal mismatch — causes output error at high gain |

Common chips: LM358 (dual, single supply), TL072 (low noise, audio), LM324 (quad), OPA2134 (precision audio).

---

## 10. Power Supplies & Regulation

### AC to DC Process

```
Mains AC → Transformer → Bridge Rectifier → Filter Cap → Regulator → Clean DC
```

1. **Transformer** — step down mains voltage
2. **Bridge rectifier** — both AC half-cycles become positive DC
3. **Filter capacitor** — smooth pulsating DC (ripple: `ΔV ≈ I / (f × C)`)
4. **Regulator** — hold output constant despite load and input variation

### Linear Regulators

Fixed output: 7805 (+5V), 7809 (+9V), 7812 (+12V), 7815 (+15V).

Adjustable — LM317:
```
V_out = 1.25 × (1 + R2/R1)
```

Simple, low noise, but inefficient:
```
P_wasted = (V_in − V_out) × I_load
```
Excess voltage dropped as heat — always add heatsink if dissipating > 1W.

Minimum dropout: V_in must be ≥ V_out + 2V (for standard regulators). LDO (Low Dropout) regulators work with < 0.5V headroom.

### Switching Regulators

Switch power at high frequency (100kHz+) through inductor and capacitor — efficiency 85–95%.

| Topology | Output vs Input | Example IC |
|----------|----------------|-----------|
| Buck (step-down) | V_out < V_in | LM2596, MP2307 |
| Boost (step-up) | V_out > V_in | XL6009, MT3608 |
| Buck-boost | Either | LM3578 |

More complex design but essential for battery-powered systems.

### Decoupling Capacitors

Every IC needs a capacitor (typically 100nF ceramic) placed as close as possible to its power pin. Provides local charge reservoir for fast current spikes. Prevents noise propagating through power rail. Without it, digital switching noise corrupts analog signals.

---

## 11. Filters

Filters pass some frequencies, block others. Built from R, C, L combinations.

### Types

| Filter | Passes | Blocks |
|--------|--------|--------|
| Low-pass | Low (< fc) | High |
| High-pass | High (> fc) | Low |
| Band-pass | Range around fc | Above + below |
| Band-stop (notch) | Above + below fc | Specific band |

### RC Low-Pass Filter

```
fc = 1 / (2π × R × C)
```

At fc: −3dB (signal at 70.7% of input).
Above fc: −20dB/decade rolloff per stage.

```
Example: R = 10kΩ, C = 1μF → fc = 15.9 Hz
```

**High-pass:** swap R and C positions — same formula, opposite behavior.

### Order & Rolloff

| Order | Rolloff |
|-------|---------|
| 1st | −20 dB/decade |
| 2nd | −40 dB/decade |
| 3rd | −60 dB/decade |

Cascade stages for steeper rolloff.

### Active Filters (Op-amp)

Passive filters load the source and can't amplify. Op-amp active filters provide:
- Defined gain
- No loading between stages
- Better rolloff shape

Sallen-Key topology: 2nd-order active filter with 2 resistors, 2 capacitors, and one op-amp.

### PWM → Analog

PWM signal through RC low-pass filter averages to DC. Cutoff frequency must be much lower than PWM frequency for clean output. Simple DAC equivalent when no true DAC peripheral exists.

---

## 12. Oscillators & Signal Generation

### What an Oscillator Does

Generates a periodic waveform without external input. Sustained by positive feedback.

### RC Oscillator

Resistors and capacitors set frequency. Simple, inexpensive, but frequency drifts with temperature.

### 555 Timer IC

Versatile — timer, oscillator, PWM generator with just a handful of external components.

| Mode | Output | Use |
|------|--------|-----|
| Monostable | Single timed pulse | Debounce, delay |
| Astable | Continuous square wave | Oscillator, blinker |
| Bistable | Flip-flop latch | Memory |

Astable frequency:
```
f = 1.44 / ((R1 + 2×R2) × C)
Duty cycle = (R1 + R2) / (R1 + 2×R2)
```

### LC Oscillator

Inductor and capacitor exchange energy at resonant frequency:
```
f = 1 / (2π × √(L × C))
```

More stable than RC. Used in RF circuits (AM/FM transmitters, receivers).

### Crystal Oscillator

Quartz crystal resonates mechanically at a precise frequency. Accuracy in ppm — far better than RC or LC.

Used in: clocks, microcontrollers, communication systems. Crystal frequency defines the timing accuracy of the entire system.

### Signal Types

| Shape | Contains | Use |
|-------|----------|-----|
| Sine | Fundamental only | Audio, RF |
| Square | Fundamental + odd harmonics | Digital, clocks |
| Triangle | Fundamental + odd harmonics (lower amplitude) | PWM, test |
| Sawtooth | All harmonics | Audio synthesis, sweep |

---

## 13. Measurement & Tools

### Multimeter

Measures DC/AC voltage, current, resistance, continuity, diode drop. Some also measure capacitance, frequency, temperature.

| Measurement | Connection | Notes |
|------------|-----------|-------|
| Voltage | Parallel across component | Safe, no circuit break |
| Current | In series (break circuit) | Use correct current input jack |
| Resistance | Component isolated | Never in live circuit |
| Continuity | Beeps if < few ohms | Quick wire/fuse check |

Always start at highest range, step down. Never measure resistance in a live circuit — it reads wrong and can damage meter.

### Oscilloscope

Displays voltage vs time. Essential for AC signals, PWM, transients, and timing.

Key controls:

| Control | Function |
|---------|---------|
| Volts/div | Vertical scale |
| Time/div | Horizontal scale (time window) |
| Trigger | Stabilizes waveform on screen |
| Coupling | DC = show everything, AC = remove DC offset |

Reading a waveform:
```
Vpp = divisions × volts/div
Period T = divisions × time/div
f = 1 / T
Vrms = Vpp / (2 × √2) for sine waves
```

Probes are typically 10× attenuated — set scope to 10× probe to compensate.

### Function Generator

Produces sine, square, triangle at adjustable frequency and amplitude. Used to inject test signals into circuits without building a source.

### Logic Analyzer

Captures and decodes digital signals (UART, SPI, I2C). Shows bit patterns and decoded data. Complement to oscilloscope for mixed-signal work.

### Bench Power Supply

Adjustable voltage + current limit. Always set current limit before connecting to a new circuit — limits damage if there's a fault.

---

## 14. Safety

| Voltage | Risk |
|---------|------|
| < 50V DC | Generally safe, but don't rely on it |
| 50–120V AC | Potentially lethal |
| 200–600V AC | Lethal |
| 1000V+ | Ionizes air, arc flash |
| 100kV+ | Arcs through significant air gaps |

**Rules:**
- Assume all circuits are live until proven otherwise
- One hand in pocket near live circuits — prevents current path through chest
- Discharge large capacitors before touching — they hold lethal charge after power-off (`E = ½CV²`)
- Fuses protect wires and equipment, not people — don't bypass them
- Never work alone on mains-connected circuits

---

## 15. Mental Model

```
Voltage = pressure (pushes electrons)
Current = flow rate (electrons in motion)
Resistance = friction (opposes flow, turns energy to heat)
Capacitor = spring (stores energy, resists voltage changes)
Inductor = flywheel (stores momentum, resists current changes)
Diode = one-way valve
Transistor = tap (small signal controls large flow)
Op-Amp = precision gain block (behavior set by feedback resistors)
```

**Signal path through a typical analog system:**
```
Physical world (light, temperature, sound, pressure, motion)
        ↓
Sensor → converts to small voltage or current
        ↓
Signal conditioning → amplify, filter, shift level
        ↓
Decision / processing → comparator, op-amp, or ADC into digital
        ↓
Output drive → transistor / op-amp into actuator, speaker, display
        ↓
Physical world responds
```

**Passive vs Active:**
- Passive (R, L, C) — cannot amplify. Only attenuate, store, shift in time.
- Active (transistors, op-amps) — can amplify. Require power supply.

**Frequency thinking:**
- Capacitors: low frequency → open circuit. High frequency → short circuit.
- Inductors: low frequency → short circuit. High frequency → open circuit.
- All filters are built on this duality.

**The golden debugging checklist:**
1. Is supply voltage correct at every stage?
2. Is ground connected everywhere it needs to be?
3. Are polarized components (caps, diodes) oriented correctly?
4. Is load drawing too much current (causing voltage sag)?
5. Is there unwanted oscillation? (add decoupling cap near IC)
6. Is the signal level appropriate for the next stage?
7. Are you measuring correctly — voltage in parallel, current in series?

---

## 16. Applications

> Topic titles only.

- Resistor current limiter for LED
- Voltage divider for sensor interfacing
- Battery series/parallel cell selection
- RC timing circuit with 555 (monostable)
- 555 astable oscillator / LED blinker
- NTC thermistor temperature sensing
- LDR light sensing with voltage divider
- AC mains to DC regulated supply (transformer + bridge + cap + 7805)
- LM317 adjustable voltage regulator
- Zener shunt voltage reference
- Transistor switch driving a relay
- MOSFET high-current load switch
- Flyback diode protection on inductive load
- BJT common-emitter amplifier
- Op-amp inverting amplifier
- Op-amp non-inverting amplifier
- Op-amp voltage follower (buffer / impedance match)
- Op-amp summing audio mixer
- Op-amp comparator threshold detector
- Schmitt trigger for noisy signal conditioning
- RC low-pass filter (audio or sensor smoothing)
- RC high-pass filter (AC coupling, remove DC offset)
- Active Sallen-Key 2nd-order low-pass filter
- LC band-pass filter for RF selectivity
- PWM → analog voltage via RC filter
- Full-wave bridge rectifier
- Capacitor ripple filter for power supply
- Switch-mode buck regulator module
- Boost converter for battery-powered 5V from 3.7V
- Decoupling capacitor network for IC power pins
- Crystal oscillator reference circuit
- LC oscillator for RF carrier
- Audio tone control (bass + treble filters)
- Class-A single transistor audio preamplifier
- Push-pull (Class AB) audio output stage
- Transformer-isolated mains power supply
- Reverse polarity protection diode
- Overvoltage clamping with TVS diode
- Multimeter component testing procedure
- Oscilloscope probe calibration and waveform reading
- Function generator test signal injection workflow