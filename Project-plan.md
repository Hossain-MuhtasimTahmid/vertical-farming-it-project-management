# Project charter and delivery plan

[Project guide](README.md) · [Schedule](Schedule.csv) · [Acceptance](Assurance.md)

## Investment decision

Verdant Canopy plans to measure temperature, humidity, CO₂, pH and light across its growing towers. The charter targets a 12% reduction in HVAC and lighting demand. A room average can hide a rack-level problem, so the design retains location with each measurement.

### Five competing investments

| Project | Capital cost | Five-year NPV at 10% | Weighted score / 10 |
|---|---:|---:|---:|
| Smart sensors | $750,000 | +$121,881 | 8.60 |
| Restaurant portal | $140,000 | +$163,263 | 6.48 |
| Food safety tracker | $220,000 | −$49,415 | 6.12 |
| AI disease detector | $550,000 | −$143,250 | 5.82 |
| Robotic harvesters | $1,350,000 | −$117,994 | 5.78 |

The sensor case assumes $290,000 annual gross savings less $60,000 maintenance, giving $230,000 annual net cash flow. Five equal year-end flows discounted at 10% give a present value of $871,881. Deducting the initial investment gives $121,881 NPV. Simple payback is 3.26 years. Break-even annual net savings are about $197,848. A 15% shortfall in net savings would put the investment below break-even.

| Criterion | Weight | Sensors | Portal | Tracker | Detector | Harvesters |
|---|---:|---:|---:|---:|---:|---:|
| Financial contribution | 20% | 8 | 9 | 4 | 3 | 4 |
| Strategic alignment | 18% | 10 | 6 | 6 | 8 | 9 |
| Operational efficiency | 16% | 9 | 5 | 5 | 7 | 8 |
| Sustainability and resources | 14% | 10 | 3 | 4 | 7 | 5 |
| Technical feasibility | 12% | 8 | 9 | 9 | 4 | 4 |
| Food safety | 10% | 7 | 4 | 10 | 8 | 5 |
| Speed | 10% | 7 | 9 | 8 | 4 | 4 |

Multiply each rating by its weight and sum the seven products. Strategic alignment, efficiency and sustainability carry 48% together. Those priorities explain why sensors lead despite slower payback. The portal remains the stronger option if the sole objective is NPV.

The portfolio exercise compares projects under a $1 million ceiling and six available engineers. A restaurant ordering portal addresses sales but leaves farm efficiency unresolved. The sensor proposal uses four engineers and $750,000. A separate $220,000 food safety tracker would bring combined spending to $970,000, leaving $30,000. Its staffing still needs confirmation. The tracker, sales portal, AI forecasting and physical expansion are outside this project.

## Delivery responsibilities

The project manager coordinates procurement, schedule and scope. Four technical roles cover architecture, hardware and firmware, integration, and field networks. Operations provides reference observations and accepts the trial. The sponsor authorizes spending and scope changes. Confirm specialist availability before concurrent work starts.

| Work package | Activities | Responsible lead | Evidence at completion |
|---|---|---|---|
| Definition | A–C | Architect and project manager | Rack survey, vendor comparison, signed measurement specification |
| Design | D–F | Hardware, architecture and controls leads | Enclosure drawings, data schema and control rules |
| Procurement | G–H | Project manager | Accepted devices, server inventory and warranty records |
| Installation | I–L | Field and firmware leads | Rack map, tested firmware and running hub |
| Qualification | M–N | Hardware lead and architect | Calibration and network reports |
| Integration | O | Controls lead | Witnessed interface and override checks by 30 July |
| Validation | P–Q | Operations and architect | Reference comparison and failure review by 3 September |
| Transition | R–S | Operations | Trial record by 17 September and training by 24 September |
| Closure | T | Project manager | Sponsor decision and lessons learned by 1 October |

## Schedule calculation

Use the three-point triangular mean (low + mode + high) / 3. E, J and P use skewed estimates of 1, 2 and 6 weeks. Their triangular mean is 3 weeks and variance is 1.167 weeks². Beta-PERT would give 2.5 weeks. Use the triangular means throughout. Week zero starts on 4 January. ES is the latest predecessor finish and EF adds duration. Starting from week 39, LF is the earliest successor late start and LS subtracts duration. Total float equals LS minus ES.

The critical sequence A–B–C–D–G–I–L–M–O–P–Q–R–S–T sums to 39 weeks. F has 16 weeks of float. J and N each have one. E, H and K share nine weeks across the entire branch. Do not add their allowances together.

**How to read the Group 2 float table.** K finishes at week 17. N starts at week 25 after mounting, giving K eight weeks of free float. N can start as late as week 26 because calibration ends at week 27. K therefore has nine weeks of total float.

## Procurement and cost control

The charter provides a total investment and annual operating costs. Individual work-package costs belong to the separate [yen scenario](Controls.md). At vendor selection, compare environmental suitability, replacement terms, accuracy, lead times and support costs. The proposed 15% surplus applies to microcontrollers. Assuming one per node, this means 180 spare controllers beyond the 1,200 installed nodes.

Every Friday the project manager reports accepted milestones, actual cost, open commitments, remaining uncommitted forecast and the next two weeks of constraints. Sum those three cost components without counting invoices twice. Escalate any forecast above $750,000 or finish beyond 1 October to the sponsor immediately.

Each change record needs an ID, requester, reason, affected activities, cost delta, revised finish, test impact and decision date. The architect assesses feasibility and operations reviews disruption. Record sponsor approval before revising the baseline. Keep the prior version in Git and communicate the revised dates to vendors and operators.
