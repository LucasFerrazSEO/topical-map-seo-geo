# Topical map example for a local dental clinic

Quenverly Dental is a fictional clinic with one office in Austin, Texas. The map has 13 topics and only 10 of them are pages. No search volume appears here, because a teaching example should not carry numbers that nobody measured.

| File | Use |
|---|---|
| [`map.json`](map.json) | The full map |
| [`map.csv`](map.csv) | The same nodes for a spreadsheet |
| [`diagram.md`](diagram.md) | Diagram and outline |

## The starting point

The clinic has three pages: the home page, teeth whitening and an old page about opening on Saturday. The owner asked for "one page for each treatment, each price and each nearby city", which would mean dozens of pages.

## Three topics that did not become pages

### Dental implant cost

**Decision:** section of the implants page.

The price is part of the choice, and the clinic has one price table. A separate page would leave the treatment page without the answer that patients look for first.

### Dentist open on Saturday

**Decision:** merge into the emergency page.

The old page repeats the emergency page and changes the day. The clinic redirects the old URL and keeps the opening hours in one place, which also avoids two pages with different hours.

### Dentist in Round Rock

**Decision:** skip.

The clinic has no office there. The page would be the Austin page with another city name, which is close to what Google describes as doorway abuse ([EV-17](../../data/EVIDENCE.md#ev-17)).

## Before and after

| | Before | After |
|---|---|---|
| Pages | 3 | 10 |
| Pages the owner had asked for and that were not created | | One per price and per nearby city |
| Opening hours | On two pages | On one page |
| Payment information | Nowhere | One page that every treatment can link to |
| Path from an informational page to an appointment | None | Every support page links to a treatment or to the emergency page |

## What to copy from this map

- The payment page exists because the answer is the same for all treatments;
- the page about care after an extraction has low business value and still deserves to exist, because patients call to ask about it;
- the teeth whitening page stays as it is, and `keep` is a decision too.

## Check it

```
python -m topicalmap validate examples/dental-clinic/map.json --strict
```
