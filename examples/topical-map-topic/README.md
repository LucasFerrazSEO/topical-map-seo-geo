# Topical map of the subject topical map

This is the real map behind this repository. It has 10 topics and 6 of them are pages. The numbers in it were measured on 2026-12-22, and each one carries its source, date and origin in the file.

| File | Use |
|---|---|
| [`map.json`](map.json) | The full map |
| [`map.csv`](map.csv) | The same nodes for a spreadsheet |
| [`diagram.md`](diagram.md) | Diagram and outline |

## What was measured

The organic results of Google in the United States were read through SerpApi. The results of three queries were then compared with the results of "topical map seo".

| Query | URLs shared with "topical map seo" | Decision |
|---|---|---|
| topical map example | 3 | Section of the guide |
| topical map template | 3 | Section of the guide |
| topical map | 0 | Skip |

No GitHub repository was among the 9 organic results read for "topical map seo".

## Limits of this reading

It is one reading, on one day, in one country, through one tool. Results change with the day, the place and the device. Treat the numbers as a dated clue and measure again before using them in your own map.

## Three decisions to look at

### Topical map without the word SEO

**Decision:** skip.

The query "topical map" alone returns topographic maps. The organic results are map viewers, such as the one from USGS, and none is about SEO. The two queries differ by one word and share no URL. A tool that groups queries by similar words would have put them together.

This is also why the central entity is written as "topical map (SEO)" and why topographic maps are listed in `out_of_scope`.

### Example and template

**Decision:** section of the guide, for both.

Three shared URLs is a borderline number. It is too high to say that the queries are separate subjects and too low to say that they are the same one. There is no official threshold, so the overlap did not decide.

The goal decided. Who asks for an example or a template is learning to build a map, and the same guide holds the first result for these queries. The template is a file to download inside the guide.

### Topical map generator

**Decision:** skip.

The query belongs to the subject, and a page about it would be easy to write. Who searches for it wants a tool that writes the map. This repository has a validator, which checks a map that a person has planned. The page would disappoint the visitor, so the map has a page for the validator and none for the generator.

No overlap was recorded for this query. The reason in the file is about what the repository offers, and it does not depend on a number.

## What to copy from this map

- Each number has a source and a date, so anyone can repeat the reading and compare;
- the reason of a borderline case says that it was borderline;
- a topic can belong to the subject and still stay out, when the site does not have what the visitor wants;
- query fan-out has one page in this map. Google says that separate content for every variation of a search, made primarily to manipulate rankings or AI responses, violates its policy on scaled content abuse ([EV-02](../../data/EVIDENCE.md#ev-02)).

## Check it

```
python -m topicalmap validate examples/topical-map-topic/map.json --strict
```
