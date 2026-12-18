# From boarding to a complete fare journey

[Case overview](README.md) · [Change plan](change-plan.md) · [Pilot scorecard](pilot-scorecard.md)

I adapted my original BPMN models into the simplified flowcharts below for this Dalhousie case study. The first map covers boarding at one stop. The second extends the process to include the ride, exit, settlement and reporting. The additional steps explain why comparing diagram lengths would tell us little about service speed.

## Boarding at one stop

**AS-IS model from the course case**

```mermaid
flowchart TD
    A["Passenger waits at stop"] --> B{"Correct route?"}
    B -->|No| A
    B -->|Yes| C{"Assistance needed?"}
    C -->|Yes| D["Driver assists boarding"]
    C -->|No| E["Present fare or pay"]
    D --> E
    E --> F{"Fare accepted?"}
    F -->|Yes| G["Find a safe place"]
    F -->|No| H["Follow fare resolution procedure"]
    H -->|Resolved| G
    H -->|Cannot board| I["Leave bus"]
    G --> J["Driver checks that boarding is complete"]
    I --> J
    J --> K["Close doors and depart"]
```

The rider checks the route, requests assistance when needed and presents a pass or ticket, pays cash or follows the fare-resolution process. The driver supports safe boarding, deploys the ramp or lowers the bus where required, and departs when boarding is complete.

**What I would verify in the field.** Which delays come from finding a ticket, resolving a payment, moving through the doors or waiting for space? I would observe both busy and quiet stops and check the actual procedures with frontline staff. This diagram represents the assumptions in the class case.

## A journey with tap-off enabled

**TO-BE model for the proposed distance-fare trial**

```mermaid
flowchart TD
    A["Check fare window before travel"] --> B["Board with assistance if needed"]
    B --> C{"Payment method?"}
    C -->|Cash| D["Pay flat fare and record boarding"]
    D --> E["Ride and exit without a tap"]
    C -->|Electronic or pass| F["Tap on"]
    F --> G{"Accepted?"}
    G -->|No| H["Retry or follow staff procedure"]
    H -->|Retry| F
    H -->|Unresolved| I["Use agreed fallback"]
    G -->|Yes| J["Record journey and confirm entry"]
    J --> K{"Matched exit at an open door?"}
    K -->|Yes| L["Apply fare rules and pass coverage"]
    K -->|Missing or unusual| M["Flag trip for review and correction"]
    M --> N["Explain charge and adjustment process"]
    L --> O["Settle fare or record covered trip"]
    E --> P["Report aggregate operations"]
    O --> P
    N --> P
```

This diagram shows the fuller design contemplated for later pilot stages. Stage A would require only tap-on at the flat fare. Cash would keep its own path throughout.

| Moment | Passenger and driver | Fare system |
| --- | --- | --- |
| Before travel | A passenger compares the published windows for their route. | Show the applicable period before travel. Use approved rules. Live crowding informs future reviews only. |
| Entry | The driver assists as needed. The passenger taps an eligible card, wallet or pass, or pays cash. | Confirm the tap visibly and audibly, record route, stop and time, and check entitlement. Keep cash counts distinct. |
| During travel | The driver can focus on the trip and passenger needs. | Compare journey events with independent passenger counts. Never assume that every person paid electronically. |
| Exit in stages B and C | Electronic riders tap at an accessible exit while doors are open. | Match the exit with the open journey and stop. Use door state and location to flag anomalies. |
| Settlement | A rider can see the charge and request a correction. | Apply the rule version for the trip, check pass coverage, reconcile payment and record exceptions. |

### Proposed fare rules

A distance-band fare multiplied by a published time factor is the initial calculation for eligible pay-per-trip journeys. Transfers, concessions, caps and approved minimum and maximum fares also apply. The pilot would test discounts only. Qualifying passes would retain their existing coverage, with no additional charge on covered trips.

The course comparison with Sydney's Opal system led me to choose published time windows. A rider deciding when to leave needs a price they can check in advance. Actual amounts, distance bands and a grace period for late buses would need policy approval.

## How I would test the requirements

These examples translate the course proposal into acceptance scenarios for a future pilot. They have not been executed against a transit system.

| Scenario | Given and when | Expected behaviour |
| --- | --- | --- |
| 01 · Cash | A rider without a phone or bank card pays the flat cash fare. | Count one cash boarding. Require no tap-off. Explain where a reloadable card can be bought and topped up with cash. |
| 02 · Valid pass | A covered U-Pass, monthly or employer pass is tapped. | Record the journey and apply the entitlement. No extra charge on the covered trip. |
| 03 · Failed validation | An entry reader rejects a tap. | Give clear feedback, allow a retry and direct unresolved cases to the agreed fallback procedure. |
| 04 · Accessible boarding | A passenger needs the ramp or a different exit. | Provide assistance and a usable path to validation. Flag the assisted stop for separate reporting. |
| 05 · Closed doors | Someone tries to tap off between stops. | Keep the journey open. Accept an exit only at a stop with open doors. Flag repeated anomalies for review. |
| 06 · Missing exit | An electronic journey remains open at the end of service in stage B or C. | Flag the incomplete trip. Apply the approved default rule where relevant, explain how to request a correction and count the exception. |
| 07 · Duplicate tap | A second tap occurs at a shared door. | Check journey state and door context before recording another event. Avoid a duplicate charge or accidental closure. |
| 08 · Time boundary | A passenger boards in an eligible window and exits after it closes. | Apply the approved tap-on time rule to the trip. Display the calculation and allow a dispute. |

A door check cannot establish that someone actually left the bus. Compare exit counts with passenger counters and review unusual patterns. A mismatch alone is insufficient evidence of misuse. If the extra controls prove too costly or slow, reassess whether distance pricing warrants tap-off.
