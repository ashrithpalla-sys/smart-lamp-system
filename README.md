# LeLamp 🤖💡

An expressive 6-DOF robotic lamp that sees, reacts, remembers, and converses.

LeLamp combines computer vision, robotics, memory systems, and LLM reasoning to create a social robotic companion.

---

# Features

## 👁 Perception

- Real-time camera processing
- Face detection
- Gaze-based engagement detection
- YOLO object recognition
- Multi-user identification
- Voice emotion estimation


## 🧠 Memory

- Persistent scene memory
- Object location tracking
- User profiles
- Behavior learning


## 🎭 Expression

- 6-DOF motion
- LED emotions
- Voice interaction
- Attention-seeking behaviors


## 💬 Conversation

The lamp can answer questions about previous observations:

> "Where is my phone?"

> "I last saw your phone on the desk."


---

# System Architecture
Sensors

|
v

Perception Pipeline

|
v

World Model

|
+-------------+
| |
v v

Behavior Memory

|
v

Hardware Layer

|
+-------------+
| |

---

# Demo Scenario

## 1. Engagement Detection

User looks at lamp.

Lamp detects attention.

IDLE → ENGAGED

## 2. Attention Seeking

User ignores lamp.

Lamp attempts re-engagement:

- head movement
- LED animation
- sound

phone → desk
cup → table
book → shelf

## 3. Memory Formation

Lamp observes:



## 4. Memory Recall

User asks:

"Where is my phone?"

Lamp responds:

"I last saw your phone on the desk."


---

# Running

Install:

```bash
pip install -r requirements.txt
python -m app.simulation.demo #Simulation
python -m app.main #Physical hardware



---

# `docs/architecture.md`

```markdown
# System Architecture

## Overview

LeLamp follows a perception → world model → action architecture.


## Perception Layer

Responsible for understanding the environment.

Components:

- Camera
- Face detection
- Gaze estimation
- Object detection
- Voice analysis


## World Model

Maintains current understanding:

- user presence
- engagement
- objects
- emotion
- conversation context


## Behavior Layer

Uses a finite state machine:

States:

- IDLE
- ENGAGED
- WAITING
- ATTENTION_SEEKING


## Memory Layer

Stores:

- objects
- users
- interactions
- behavior outcomes


## Action Layer

Controls:

- servos
- LEDs
- speaker


## Hardware Abstraction

The same behavior code runs on:

- simulation
- Arduino hardware