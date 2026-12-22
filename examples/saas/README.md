# Topical map example for a software company

Larkmat is a fictional product that handles class booking and membership billing for yoga and pilates studios. Its competitor BendDesk is fictional too. The map has 14 topics and 10 of them are pages.

| File | Use |
|---|---|
| [`map.json`](map.json) | The full map |
| [`map.csv`](map.csv) | The same nodes for a spreadsheet |
| [`diagram.md`](diagram.md) | Diagram and outline |

## The starting point

The site has five pages: the home page, two feature pages, integrations and pricing. The team planned to add one page for each feature, each integration, each competitor and each style of yoga. That plan follows the menu of the product. The map starts from what the buyer needs to decide.

## Three topics that did not become pages

### Class scheduling feature

**Decision:** merge into the home page.

Scheduling is what defines the product. A page about it says what the home page should say, and the two would answer the same search. The screens move to the home page and the old URL is redirected. Billing keeps its own page, because buyers evaluate it separately.

### Calendar sync

**Decision:** section of the integrations page.

It is one switch in the settings, and two sentences explain it. The QuickBooks integration has its own page because the setup has choices and the accountant of the studio takes part in the decision.

### Hot yoga studio software

**Decision:** skip.

Nothing in the product changes for this studio, so the page would be the home page with one more word. Google says that separate content for every variation of a search, created primarily to manipulate rankings or AI responses, violates its policy on scaled content abuse ([EV-02](../../data/EVIDENCE.md#ev-02)).

The fourth topic is "Larkmat vs BendDesk", a section of the page for people who look for a BendDesk alternative. Both compare the same two products, and one table is easier to keep correct.

## Before and after

| | Before | After |
|---|---|---|
| Pages | 5 | 10 |
| Existing pages kept, improved and merged | | 2, 2 and 1 |
| New pages | | 6 |
| Pages by use case | None | Pilates studios and independent teachers |
| Buyer who already uses another system | No answer | One page with differences and migration steps |
| Integrations with their own page | None | One |

## When does a use case deserve a page?

A use case deserves a page when the product works in another way for that customer. A pilates student books a numbered reformer. An independent teacher has another plan and teaches in several places. Yoga studios are most of the customers, so the home page already speaks to them.

## What to copy from this map

- **An honest comparison:** the BendDesk page says who should stay with BendDesk and shows the date when each difference was checked;
- **Migration inside the comparison:** the fear of moving the data is part of the decision, so the steps are on the same page;
- **Rule and tool on separate pages:** the guide to a no-show policy is useful with any system, and it leads to the feature that applies the rule;
- **Students out of scope:** yoga poses attract people who practice, and they do not buy studio software.

## Check it

```
python -m topicalmap validate examples/saas/map.json --strict
```
