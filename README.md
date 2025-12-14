\# Authentication Risk Scoring Engine



\## Overview

This project implements a risk-based authentication decision engine

that evaluates login attempts using contextual security signals

instead of binary allow/deny logic.



Risk-based authentication is widely used in modern IAM, fraud

detection, and zero-trust systems.



---



\## Problem Statement

Traditional authentication systems rely on static rules that often

generate false positives or miss subtle attack patterns. A

risk-scoring approach allows security teams to make informed,

context-aware decisions.



---



\## Risk Factors Considered

\- Account sensitivity (admin vs standard user)

\- Authentication outcome (success/failure)

\- Time-based access anomalies

\- New or unfamiliar IP addresses



---



\## Output

Each login event is assigned:

\- Numerical risk score (0–100)

\- Risk level (LOW / MEDIUM / HIGH)

\- Human-readable reasoning



---



\## Why This Matters

Risk-based scoring reflects real-world security decision-making and

allows SOC teams to prioritize alerts effectively while minimizing

noise.



---



\## Disclaimer

All data is synthetic and used solely for educational and defensive

purposes.



