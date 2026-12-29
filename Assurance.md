# Risk, quality and operational acceptance

[Project guide](README.md) · [Delivery plan](Project-plan.md)

## Controls from the project charter

The team proposes moisture-resistant sensor enclosures and two-point calibration for high humidity. Power continuity measures include UPS backup for the central MQTT brokers and surge protection. The project manager requests spare microcontrollers during vendor selection.

Operations tracks packet delivery and uptime continuously, archives raw and aggregated readings in cloud storage and compares utility bills monthly. Quarterly reviews track the five-percentage-point gross margin target. At month nine, document equipment failures and lessons for future analytics. These are targets and proposed controls. The test procedures below expand on the team charter.

## Proposed operating model

Each observation carries a device ID, tower and rack, timestamp, measurement, unit and quality flag. The hub maps devices to locations, checks freshness and routes valid readings to the control interface. Operators review exceptions. Maintain a separate record of requested actions, acknowledgments and manual overrides.

Before procurement, the architect and farm manager must agree on measurement types, acceptable error by channel, sampling interval, stale-data timeout and maximum recovery time. Record these in the signed specification at C. Hold acceptance if the applicable threshold is missing.

## Initial risk register

Ratings are qualitative planning judgments. Reassess weekly and record residual risk after mitigation.

| Event | Likelihood / impact | Trigger | Owner and response |
|---|---|---|---|
| Late sensor shipment | Medium / high | Delivery forecast beyond week 18 | PM checks alternate supply and partial shipments, then reruns the critical path |
| Moisture damage | Medium / high | Sample enclosure fails inspection | Hardware lead holds the batch and repeats qualification after correction |
| Incorrect location mapping | Medium / high | Rack label differs from hub inventory | Field lead isolates affected devices and reconciles every ID in the batch |
| Calibration drift | Medium / high | Reference error exceeds specification | Hardware lead flags readings, recalibrates or replaces units and repeats comparison |
| Lost connectivity | Medium / high | Stale timestamps or failed recovery | Architect checks coverage, tests reconnection and verifies duplicate handling |
| Unintended control action | Low / high | Command differs from approved rule | Controls lead stops the trial, restores the approved manual procedure and investigates |
| Resource conflict | Medium / medium | Concurrent tasks need the same specialist | PM reschedules work within shared float and escalates any remaining conflict |

## Acceptance checklist

All tests are pending. Each evidence record must identify the tester, date, device or zone, expected result, actual result, pass or fail, defect ID and retest outcome.

| Test | Activity | Pass condition | Evidence |
|---|---|---|---|
| AT1 Inventory | L | 1,200 distinct installed IDs map to their physical racks. Spares are separate. | Signed asset export |
| AT2 Accuracy | M, P | Every accepted channel meets its agreed tolerance against a reference instrument. | Paired readings and error report |
| AT3 Network | N | Simulated interruption produces an alert, recovery within the agreed limit and no duplicate records. | Timestamped event log |
| AT4 Controls | O | Simulated valid inputs match the approved rule table. Stale inputs cannot trigger a new action. Manual override works. | Witnessed test script |
| AT5 Trial | Q, R | Operations completes the two-week trial with no unresolved critical failure. | Failure register and shift log |
| AT6 Training | S | Maintenance staff demonstrate replacement, mapping, recalibration and escalation without coaching. | Competency checklist |

## Failure review and handover

At Q, record each failure mode, cause, effect, current detection method, severity, likelihood and detection difficulty. Assign a corrective action, owner and due date. Retest critical failures before the trial. For example, a frozen reading can look plausible while conditions change. Simulate a stalled timestamp and verify that the hub flags the channel and blocks automatic action.

At each shift change, review offline devices and outstanding overrides. For an anomaly, identify the rack, compare against a reference, isolate unreliable data and notify the shift lead. Follow the farm’s approved manual procedure until the controls lead clears restoration. Log the repair and verify new readings before closing the incident.

At T, archive the asset register, configuration versions, recovery instructions, supplier contacts, calibration history, test reports, training record and open actions. Operations accepts support ownership and the sponsor records acceptance, conditional acceptance with deadlines, or rejection with reasons.

## Benefits review

Before activation, collect electricity and water usage and harvested mass over a representative crop cycle. After handover, compare kWh/kg and litres/kg for comparable crops and growth stages. Record changes in lighting, weather and production volume alongside the ratios. Operations owns the review after the first full cycle. No savings are claimed before measurement.
