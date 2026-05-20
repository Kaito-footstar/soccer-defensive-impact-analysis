# Soccer Defensive Impact Analysis

## Overview

This project analyzes defensive actions in football using StatsBomb Open Data.

The goal of this project is to measure how much a defensive action reduces attacking danger.

Most football statistics only count defensive events such as tackles or interceptions.

However, this project focuses on:

- How dangerous the situation was before the action
- How much danger was reduced after the action

This project builds a simple Defensive Impact (DI) metric using event data and spatial features.

---

## Objective

The purpose of this project is to:

- Analyze football defensive actions
- Measure danger reduction quantitatively
- Practice data analysis and feature engineering
- Improve machine learning and analytics skills

---

# Data Source

- StatsBomb Open Data
- Match event data in JSON format

---

# Defensive Events Used

- Block
- Interception
- Pressure
- Clearance
- Duel
- 50/50
- Ball Recovery

---

## Basic Features

- Event type
- Player name
- Team name
- Event location
- Match timestamp

### Goal Distance

Distance from event location to the center of the goal.

Shorter distance means higher danger.

### Goal Angle

Central positions are more dangerous than wide positions.

### Before / After States

For each defensive event:

- Previous event = before state
- Next event = after state

This allows state transition analysis.

---

# Defensive Impact (DI)

## Danger Model

Danger is defined using:

- Distance to goal
- Angle to goal

Danger = cos(angle) / (distance + 1)

### Assumptions

- Closer positions are more dangerous
- Central positions are more dangerous

---

## Defensive Impact

DI = Danger_before - Danger_after

# Results

## Event Analysis

Average DI by event type:

| Event | Result |
|---|---|
| Clearance | Highest |
| Block | High |
| Duel | Medium |
| Pressure | Negative |
| Ball Recovery | Negative |

### Interpretation

- Clearances and blocks strongly reduced danger
- Pressure often had delayed effects
- Some defensive actions did not reduce immediate danger

---

## Player Analysis

Top players included:

- Raphaël Varane
- Sergio Ramos
- Virgil van Dijk

These players showed high total defensive impact values.

---

# Discussion

This project showed that defensive actions can be analyzed using danger reduction instead of simple event counts.

The results were mostly consistent with football knowledge.

For example:

- Blocks reduced danger strongly
- Clearances moved the ball away from goal
- Pressure sometimes failed to reduce immediate danger

---

# Limitations

This project still has some limitations and problems.

## Current Problems

- Only one-event transitions are used
- No tracking data
- No player positioning model
- Simple danger function
- Only consider distance and angle

Pressure and interceptions may show stronger effects after several events instead of immediately.

---

# Future Improvements

## Multi-event Analysis

Use multiple future events instead of only one next event.

## Machine Learning

Train ML models to estimate danger reduction.

## Tracking Data

Use player positioning and defensive shape.

## Advanced Metrics

Combine with xThreat or EPV models.

---

# Tech Stack

- Python
- pandas
- NumPy
- matplotlib
- mplsoccer
- StatsBomb Open Data

---
