# Verdant Canopy | Vertical farming IT project

**Group 2 · Academic case study · Hossain Muhtasim Tahmid**

A vertical farm has $1 million to invest. An ordering portal offers the highest financial return, but it cannot tell operators which growing racks are wasting energy. Our team recommended a network of **1,200 sensors across 45,000 square feet** to guide climate control and provide data for future automation.

| Investment case | Delivery plan | Staffing decision | Week 21 simulation |
|---|---|---|---|
| $750,000 capital cost | 39 weeks, 20 activities | Peak demand falls from 9 to 7 engineers | Cabling is 50% complete against 75% planned |
| $121,881 projected NPV | 4 Jan to 1 Oct 2027 | No change to finish date | ¥300,000 over budget |

**My contribution.** The research report credits Tahmid with the executive summary and theoretical framework. The investment recommendation, work breakdown, network analysis and scenarios are presented here as team work. Verdant Canopy is hypothetical. All savings and progress figures are modeled.

## Three decisions from the case

1. **Prioritize operating efficiency.** Sensors score 8.60/10 across seven criteria. The ordering portal scores 6.48 despite a $41,382 advantage in net present value. [Compare all five investments](Project-plan.md).
2. **Move control design before adding headcount.** Shifting activity F from weeks 10–11 to 14–15 removes two overloaded weeks. [Inspect the resource and cost model](Controls.md).
3. **Protect the cabling milestone.** Mounting needs both cabling and firmware. Once the two branches finish together, accelerating either one alone cannot bring mounting forward. [Compare recovery options](Controls.md#schedule-compression).

## Project files

- [Group 2 presentation · PowerPoint](Sensor-Schedule.pptx?raw=true) covers triangular estimates, activity-on-node and activity-on-arrow diagrams, and the critical path.
- [Activity dataset](Schedule.csv) lists estimates, dependencies, dates, equipment, staffing and scenario costs.
- [Risk register and acceptance tests](Assurance.md) connect equipment risks to field checks and handover.
- [Python verification](verify_schedule.py) checks the schedule, resource peaks, scenario durations and earned value. Download the repository and run `python verify_schedule.py` with Python 3.9 or newer. No packages are required.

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

## Source material

The [source guide](Controls.md#source-guide) maps the analysis to the four Group 2 presentations and portfolio research report. The USD investment case and JPY scheduling exercise use separate budgets. The presentation copy omits personal identifiers from the cover.
