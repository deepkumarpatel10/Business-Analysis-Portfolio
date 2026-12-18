# Halifax Transit boarding and fare redesign

**Deep Patel** · Master of Digital Innovation, Dalhousie University · First term · DGIN 5202

**Academic change management simulation.** I treated this first-term course project as a proposal to a transit decision-maker. It was a classroom exercise with no client engagement or live deployment. The targets below describe what a pilot would test.

[Read the four-page PDF brief](Halifax-Transit-Case-Study.pdf) · [Compare the process maps](process-design.md) · [Explore the change plan](change-plan.md) · [Review the scorecard](pilot-scorecard.md)

## What if faster boarding just moves the queue to the exit?

A passenger might save time tapping a card at the front door, then wait behind several people tapping off at the back. A study of boarding alone could show an improvement while the bus spends just as long at the stop.

I proposed measuring the **full time the doors are open, per person getting on or off**. I would test contactless boarding at the existing flat fare first. If exit queues or incorrect charges offset the benefits of distance pricing, the simpler tap-on option would remain available.

## How I developed the proposal

- **Discovery.** I interviewed one regular rider who described queues at Mumford and Bridge terminals, uneven crowding and the cost of short trips. I used that account to identify questions for observation. It cannot establish a system-wide delay or its cause.
- **Process design.** I mapped the passenger and driver workflows in Business Process Model and Notation (BPMN). I added a fare system to the proposed process and specified how it would handle failed taps, missed exits, cash and pass entitlements.
- **Change management.** Class discussions helped me assess seven affected groups. A student with an 8 a.m. class has little freedom to change departure time. I proposed optional off-peak discounts with no peak surcharge during the pilot.
- **Decision support.** I prepared a staged pilot, a scorecard with owners and a presentation plan for a simulated council decision. The request was to authorize a baseline study and a limited trial.

[![Proposed schedule. Baseline in months 1 to 4 overlaps preparation in months 3 to 8. The three trials run in months 9 to 20, followed by evaluation in months 21 and 22.](assets/pilot-roadmap.svg)](change-plan.md)

## What would count as success?

| Proposed measure | Pilot target | What could mislead the team |
| --- | --- | --- |
| Door-open time per passenger movement | 10% lower after three pilot months | Measuring only boarding could hide a queue at the exit. |
| First-time fare accuracy | At least 98% | People may give up on disputes. Include a random monthly audit. |
| Recurring fare-collection cost per trip | At or below baseline for six months, then 5% below by month 12 | Total costs can rise with ridership. Track installation separately. |

I would compare similar routes in the same season, check affordability for people on fixed schedules and report assisted stops separately. No individual driver would be ranked by speed.

## Project materials

| Material | What to look for |
| --- | --- |
| [Process design and acceptance scenarios](process-design.md) | Follow the [boarding process](process-design.md#boarding-at-one-stop) and the [proposed journey](process-design.md#a-journey-with-tap-off-enabled) through routine payments and exceptions. |
| [Stakeholder and adoption plan](change-plan.md) | See how seven groups shaped the proposal, from reloadable cards to driver training. See the [passenger message](change-plan.md#passenger-message). |
| [Pilot scorecard](pilot-scorecard.md) | Check the formulas, proposed thresholds, data sources and decisions to expand, revise or stop. |

### What I would carry into an ERP implementation

I initially treated fewer complaints as evidence of better fares. Then I considered what happens when a refund process is difficult. Complaints can fall while errors persist. In an ERP project, I would check transaction records against a sample of source documents before treating a quieter support queue as a sign of improvement.

*Based on my first-term portfolio in business process and change management. The diagrams here summarize my original BPMN models for a general audience. I discussed user impacts and communications with classmates. I used ChatGPT to explore pricing options, develop poster material and prepare the public edition. The classroom jingle used Suno for vocals and music.*
