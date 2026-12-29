# Project controls | Group 2 scenarios

[Overview](README.md) · [Activity data](Schedule.csv) · [Verification script](verify_schedule.py)

## What the budgets cover

The **$750,000** business case evaluates a capital investment against other projects. The **¥16.25 million** exercise assigns costs to activities A–T to explore schedule compression and earned value. No currency conversion or common cost scope is supplied. Keep both calculations separate until the sponsor reconciles the estimates.

The portfolio screen assigns four of six engineers to the proposal. The later implementation model assumes seven engineers, six technicians and three kits. Its staffing result depends on that larger pool. Confirm availability before authorizing the schedule.

## Resource smoothing

At the earliest start dates, enclosure design (D), hub architecture (E) and controls design (F) need 4 + 3 + 2 engineers in weeks 10 and 11. F can move because it follows the requirements review and feeds integration in week 28.

| Engineering demand | W10 | W11 | W12 | W13 | W14 | W15 |
|---|---:|---:|---:|---:|---:|---:|
| Earliest start | 9 | 9 | 7 | 5 | 2 | 2 |
| Move F to W14–15 | 7 | 7 | 7 | 5 | 4 | 4 |

This move uses four of F’s 16 weeks of float. Total effort stays at 100 engineer-weeks, 75 technician-weeks and 19 kit-weeks. Mounting uses all six technicians. Calibration and network testing together use all three kits. Reserve these resources before committing to field dates.

The CSV uses zero-based elapsed weeks for ES, EF, LS and LF. The smoothed start column counts calendar weeks from one. The start and finish dates describe the original early-start schedule.

## Schedule compression

| Option | Change from preceding row | Duration | Cumulative premium | Total cost |
|---|---|---:|---:|---:|
| Baseline | None | 39 weeks | ¥0 | ¥16.25M |
| 1 | Cabling I −1 week | 38 | ¥150,000 | ¥16.40M |
| 2 | Mounting L −1 | 37 | ¥350,000 | ¥16.60M |
| 3 | Requirements C −1 | 36 | ¥600,000 | ¥16.85M |
| 4 | Cabling I and firmware J each −1 | 35 | ¥870,000 | ¥17.12M |
| 5 | Procurement G −1 | 34 | ¥1,170,000 | ¥17.42M |
| Full compression | Procurement G −1 again | 33 | ¥1,470,000 | ¥17.72M |

For a 36-week deadline, option 3 is the least expensive listed plan that meets it. The next week costs another ¥270,000 because cabling and firmware now finish together. Verify crew availability and supplier commitments before acceleration. These are planning alternatives. At week 21, completed requirements and procurement cannot be shortened retroactively.

## Earned value on 30 May 2027

At the simulated week 21 review, A–H, J and K are complete at ¥11.35M. Cabling has a ¥1M budget. It should be 75% complete, is modeled at 50% complete and has consumed 80% of its budget.

| Measure | Calculation in millions of yen | Result |
|---|---|---:|
| Planned value | 11.35 + 0.75 | ¥12.10M |
| Earned value | 11.35 + 0.50 | ¥11.85M |
| Actual cost | 11.35 + 0.80 | ¥12.15M |
| Cost variance | EV − AC | −¥300,000 |
| Schedule variance | EV − PV | −¥250,000 |
| Cost performance index | EV / AC | 0.9753 |
| Schedule performance index | EV / PV | 0.9793 |
| Combined index | CPI × SPI using full precision | 0.9552 |

The shortfall is concentrated in cabling. Schedule variance measures the value of unfinished work and cannot directly predict days late. The field lead should verify completed racks and identify blockers before the PM authorizes overtime. Firmware testing ends in week 21, freeing one technician. Check that person’s qualifications and availability before reassignment. Confirm the mounting team can still mobilize in week 23 and update the forecast weekly.

## Source guide

| Group 2 source | Material used |
|---|---|
| Vertical Farm Portfolio Selection & Decision Analysis, pp. 1–5 and 9–14 | Enterprise context, selection criteria, scoring matrix and portfolio constraints |
| IT PROJECT MANAGEMENT.pdf, pp. 2–5, 9–12 and 21–25 | Hypothetical company, ranked NPVs, strategic choice and funding fit |
| IT PROJECT MANAGEMENT PRESENTATION 2.pptx, slides 2–13 | Charter, operating costs, work packages, personnel, monitoring and milestones |
| IT Project 3.pptx, slides 2–12 | Triangular estimates, network dependencies, float and critical path |
| Group 2 – Scenarios & Possibilities IoT Smart Sensor System, pp. 2–5, 6–19 and 20–24 | Compression costs, resource matrix, smoothing and simulated earned value |

The repository adds a reproducible calculation script, break-even analysis and proposed acceptance procedures. The detailed network governs start dates where the earlier work breakdown groups tasks differently. The slides retain the team’s attribution. Original source files remain on the laptop.
