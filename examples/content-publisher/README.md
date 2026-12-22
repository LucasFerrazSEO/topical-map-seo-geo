# Topical map example for a content publisher

Wren and Trowel is a fictional online magazine in the United Kingdom about growing food at home. It earns money from subscriptions and advertising. The map has 13 topics and 9 of them are pages. No search volume appears here, because a teaching example should not carry numbers that nobody measured.

| File | Use |
|---|---|
| [`map.json`](map.json) | The full map |
| [`map.csv`](map.csv) | The same nodes for a spreadsheet |
| [`diagram.md`](diagram.md) | Diagram and outline |

## The starting point

This part of the archive has six pages: a vegetable section that lists the latest articles, three articles about growing tomatoes, a page about tomato blight and the subscription page. The editor planned one article per month of the year, one story per news announcement and a seasonal piece about flowers for Mother's Day.

A publisher has a difficulty that a shop does not have. Any popular subject seems to pay, because each visit shows an ad. The map uses another test, which is whether the reader could come back and subscribe.

## Four topics that did not become pages

### What to sow in March

**Decision:** section of the sowing calendar.

March is one month of the calendar. Twelve pages would repeat the same introduction, and each correction would have to be made in two places. The calendar has a permanent address with no year in it, and the team reviews it before each season.

### Ten tips for tomatoes, and Tomatoes for beginners

**Decision:** merge both into the tomato guide.

Three articles from different seasons teach the same steps to the same reader. The most complete one stays. It receives what each old article has of its own, and then the two old URLs redirect to it. Before doing this on a real site, check which queries bring visits to each article.

### Mother's Day flowers

**Decision:** skip.

The search is popular each spring and has flowers in it, so it looks close to the subject. The visitor wants a bouquet delivered. Google suggests that publishers ask themselves whether they produce lots of content on many topics hoping that some of it performs well ([EV-04](../../data/EVIDENCE.md#ev-04)). This page would exist for that reason alone.

## How the map treats news

The rules about peat compost return to the news with each announcement. A story per announcement would leave several old pages with rules that may no longer apply.

The map keeps one page with the current situation, the date of the last check and a dated history. Short news items can still be published, and each one links to that page. They do not enter the map, because none of them owns a lasting query.

## Before and after

| | Before | After |
|---|---|---|
| Pages in this part of the archive | 6 | 9 |
| Articles about how to grow tomatoes | 3 | 1 |
| Vegetable section | List of the latest articles | Guide for the first year, with links to each subject |
| Seasonal content | One article per month, planned | One calendar reviewed before each season |
| Path to the subscription | A button | Links from the main guide, the calendar and the variety trials |

## What to copy from this map

- The tomato blight page stays apart from the tomato guide, because a reader with a sick plant is in another moment;
- the variety trials are the content that the magazine produces itself, so the summary is open and the full tables belong to subscribers;
- the compost page serves every crop, and each crop guide links to it instead of explaining compost again;
- the subscription page is in the map with its own questions, because it is the page that pays for the others.

## Check it

```
python -m topicalmap validate examples/content-publisher/map.json --strict
```
