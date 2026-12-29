# Vertical farming | Planning a 1,200-sensor rollout

**IT project management ? Academic team case study ? Hossain Muhtasim Tahmid**

The farm needs to see where growing conditions vary across racks before it can adjust cooling and nutrient delivery. Our team selected an IoT sensor network and planned its rollout under a $1 million portfolio ceiling.

| Capital budget | Planned delivery | Critical activities | Engineering capacity |
|---|---|---|---|
| $750,000 | 39 weeks ? Jan 4 ? Oct 1, 2027 | 14 of 20 | 4 of 6 engineers |

**Key finding.** Sensor procurement determines the handover date. The data hub branch can absorb nine weeks of delay. That gives the project manager a concrete staffing option if installation falls behind. Confirm the skills needed before moving anyone from the hub team.

The analysis covers planning and validation design. Deployment, cost savings and field performance remain unverified.

[View the schedule](Schedule.csv) ? [Download the PowerPoint](Sensor-Schedule.pptx?raw=true) ? [Review the calculation](verify_schedule.py)

## Project guide

| File | What it answers |
|---|---|
| [Project charter and delivery plan](Project-plan.md) | Why fund the sensors, who owns the work and how will costs be controlled? |
| [Network schedule](Schedule.csv) | When can each task start and finish, and how much delay can it absorb? |
| [Risk and acceptance plan](Assurance.md) | What could fail and what evidence will operations require? |
| [PowerPoint briefing](Sensor-Schedule.pptx) | How do the 20 activities produce a 39-week critical path? |

## The decision that sets the finish date

Sensor procurement takes five weeks and has zero float. A one-week delivery slip moves closeout to 8 October unless the team recovers time elsewhere. Firmware testing can slip one week because rack cabling takes longer and both must finish before mounting.

~~~mermaid
flowchart LR
 A[Survey] --> B[Vendor] --> C[Requirements]
 C --> D[Enclosure] --> G[Sensor order]
 G --> I[Cabling] --> L[Mount]
 G --> J[Firmware] --> L
 C --> E[Hub design] --> H[Server] --> K[Middleware] --> N[Network test]
 L --> N
 L --> M[Calibration] --> O[Integration]
 C --> F[Control rules] --> O
 N --> O
 O --> P[Validation] --> Q[Failure review] --> R[Trial] --> S[Training] --> T[Closeout]
 classDef critical fill:#155644,color:#fff,stroke:#103a31
 class A,B,C,D,G,I,L,M,O,P,Q,R,S,T critical
~~~

Green activities form the critical path. The schedule assumes finish-to-start dependencies, five working days per week and no holiday adjustments or resource leveling.

## Sources and editorial choices

The team’s *Strategic Portfolio Management and Project Selection Analysis for Urban Vertical Farming Infrastructure* supplies the investment case. The *IoT Smart Sensor System* work breakdown supplies the target, dates and responsibilities. The more detailed *39-Week IT Project Schedule* supplies the activity dependencies and duration estimates. The CSV and adapted briefing use a recalculated backward pass. The project controls and acceptance procedures are proposed additions. Student numbers and unrelated course materials are excluded.
