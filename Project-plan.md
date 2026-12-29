# Project charter and delivery plan

[Project guide](README.md) · [Schedule](Schedule.csv) · [Acceptance](Assurance.md)

## Investment decision

Growing racks can experience different conditions even when the room average looks acceptable. A central hub will collect readings by rack so operators can investigate local variation before adjusting climate or nutrient delivery. The data also gives future analytics projects a baseline.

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

Use the three-point triangular mean (low + mode + high) / 3. The estimates are symmetric, so a beta-PERT weighting gives the same means here. Week zero starts on 4 January. ES is the latest predecessor finish and EF adds duration. Starting from week 39, LF is the earliest successor late start and LS subtracts duration. Total float equals LS minus ES.

The critical sequence A–B–C–D–G–I–L–M–O–P–Q–R–S–T sums to 39 weeks. F has 16 weeks of float. J and N each have one. E, H and K share nine weeks across the entire branch. Do not add their allowances together.

**Correction to the original slides.** K finishes at week 17. N starts at week 25 after mounting, giving K eight weeks of free float. N can start as late as week 26 because calibration ends at week 27. K therefore has nine weeks of total float. The original two-week figure conflicts with the listed dependencies. The revised briefing omits the superseded float chart.

## Cost and change control

The following working allocation is illustrative pending quotes. The case provides only the total capital budget.

| Category | Proposed USD |
|---|---:|
| Devices, enclosures and spare stock | 360,000 |
| Hub, power and network equipment | 120,000 |
| Installation and integration | 150,000 |
| Testing, training and transition | 60,000 |
| Controlled reserve | 60,000 |
| **Total** | **750,000** |

Request comparable quotes for 1,200 installed units plus 180 spares under the work breakdown’s 15% allowance. Compare accuracy, environmental suitability, delivery dates, replacement terms and total delivered price. Verify compatibility on samples before releasing the order. Confirm whether recurring support and engineering time require separate operating funds.

Every Friday the project manager reports accepted milestones, actual cost, open commitments, remaining uncommitted forecast and the next two weeks of constraints. Sum those three cost components without counting invoices twice. Escalate any forecast above $750,000 or finish beyond 1 October to the sponsor immediately.

Each change record needs an ID, requester, reason, affected activities, cost delta, revised finish, test impact and decision date. The architect assesses feasibility and operations reviews disruption. Record sponsor approval before revising the baseline. Keep the prior version in Git and communicate the revised dates to vendors and operators.
