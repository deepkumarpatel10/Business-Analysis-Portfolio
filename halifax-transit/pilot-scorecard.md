# How would we decide whether to expand the pilot?

[Case overview](README.md) · [Process design](process-design.md) · [Stakeholders and timeline](change-plan.md)

**Measurement design for a course simulation.** No operating data were collected for this scorecard. All thresholds would need to be checked against a baseline and agreed with the affected teams.

## Three proposed measures

| Measure | Definition | Owner and review | Proposed target |
| --- | --- | --- | --- |
| Stop dwell time per passenger movement | Total door-open seconds ÷ (boardings + alightings) | Operations manager, weekly by route and time window | 10% below baseline after three pilot months |
| First-time fare accuracy | 100 × (completed journeys − distinct journeys requiring correction) ÷ completed journeys | Fare and finance lead with customer service, weekly from stage B, plus a monthly audit | At least 98% |
| Fare-collection cost per passenger trip | Recurring fare-collection costs divided by total passenger trips | Finance manager, monthly with a quarterly review | At or below baseline for months 1–6 of the pilot, then 5% below baseline by pilot month 12 |

### 1. Count the time at both doors

Use stop-level door timestamps and automatic passenger counts. Count a bus's door-open interval once when doors are open simultaneously. Divide the sum of those intervals by the sum of entries and exits in the same set of stops. If sensors are missing, gather comparable manual observations before and during the trial.

Report ramp and kneeling stops separately alongside the overall result. Review access concerns, safety incidents and driver feedback with the time measure. Report by route, never as a driver ranking. Otherwise a speed target could put pressure on staff to rush boarding.

### 2. Look for errors that never become complaints

Combine journey and fare records, default fares caused by missing taps, upheld disputes, refunds and a random monthly check against the approved rules. Count a journey only once even when it appears in multiple logs. Specify the review period so that later corrections can be linked back to the original trip.

A closed trip with a default charge counts as an exception. Reconcile open, incomplete journeys separately so they cannot disappear from the report. A quiet complaints queue cannot establish accuracy. The measure is an estimate based on detected problems.

### 3. Separate recurring costs from the investment

Include payment processing, validator maintenance, support, staff time on fare exceptions and cash handling. Keep one-time installation visible in the investment case. Reconcile electronic and cash trips against independent passenger counts without adding the same trip twice. Track dispute-resolution time so reducing support cannot be mistaken for efficiency.

## Review thresholds proposed for the pilot

These bands guide routine reviews. The stricter time-based cost target still applies. Do not calculate a rate when its denominator is zero or essential records are missing. Flag the data gap instead.

| Measure | On track | Investigate | Escalate |
| --- | --- | --- | --- |
| Dwell time | At least 10% lower | Unchanged or less than 10% lower | Higher than baseline |
| First-time accuracy | At least 98% | 95% to under 98% | Under 95% or a rule causing repeated errors |
| Cost per trip | At or below baseline | Above baseline by up to 5%, or an isolated larger increase | More than 5% above baseline for two consecutive months |

Operations would review results weekly. Finance and customer service would review exceptions monthly. Senior management would receive a quarterly summary. Two consecutive red periods would trigger a process or fare-rule review. For cost, the two-month trigger is already built into the escalation rule. Repeated charging errors or safety and access concerns warrant immediate investigation.

## What else would change the decision?

- **Demand.** Compare the share of trips in published off-peak windows on incentive routes with the same windows before incentives and on similar unchanged routes. Check absolute peak passenger loads as well. Selling more passes would not demonstrate that trips moved.
- **Affordability and access.** Check costs for riders who travel only at peak times, the cash boarding share, access to reload locations, assisted boarding and how long corrections take. Pair the numbers with driver feedback and rider surveys.
- **Comparability.** Match routes, service periods and seasons. Flag events, university schedules and major service changes. A shift in ridership during a holiday could otherwise look like a pricing effect. Each comparison supports a decision but cannot prove causation on its own.
- **Data quality and privacy.** Agree on journey definitions and synchronize device times. Use route-level reporting, restrict access to journey details and set retention periods before collecting records.

## The decision

**Expand selectively** if the improvement holds up against comparable routes and the fare, access and affordability checks support it. **Revise and retest** if results vary by route, equipment or rider group. **Pause or drop a component** if its harms persist. For example, contactless boarding could continue at a flat fare even if tap-off creates an exit queue.
