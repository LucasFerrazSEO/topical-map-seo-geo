[Contents](README.md) · [Previous](03-research.md) · [Next](05-structure-and-links.md)

# Page, section or nothing

A topic deserves its own page when people search for it with a distinct goal, the business has something to say about it, and no other page of the site already answers it. If one of the three is missing, the topic becomes a section, joins another page or stays out.

This is the decision that gives a topical map its value. Listing topics is easy, and any tool can return hundreds. The work is to say no and to write down why.

## The decision in five questions

Answer in this order and stop at the first answer that decides.

| # | Question | If the answer is no |
|---|---|---|
| 1 | Does the topic belong to this business and this audience? | `skip` |
| 2 | Does someone need this answer at a different moment, or with a different goal, from the pages already in the map? | `section` of the closest page |
| 3 | Is the topic still without a page on the site? | `keep`, `improve` or `merge` |
| 4 | Does the business have something of its own to add? | `section` or `skip` |
| 5 | Can the page be complete without repeating another one? | `section` |

A topic that passes all five becomes `create`.

```mermaid
flowchart TD
  A["Belongs to the business?"] -- no --> S["skip"]
  A -- yes --> B["Different goal or moment?"]
  B -- no --> C["section"]
  B -- yes --> D["Already has a page?"]
  D -- yes --> K["keep, improve or merge"]
  D -- no --> E["Something of your own to add?"]
  E -- no --> C2["section or skip"]
  E -- yes --> F["Complete without repeating?"]
  F -- no --> C
  F -- yes --> P["create"]
```

## How to tell whether two queries want the same page

Compare the first page of results for both queries, on the same day and in the same place. If most results are the same, Google is serving one kind of page for both.

- **Many shared URLs:** one page probably answers both queries;
- **few or none:** the queries probably need different pages;
- **a number in the middle:** the overlap does not decide, so read the results and compare the goals.

There is no official threshold. Results change with the day, the place and the device, so record the number with the date and treat it as a clue. The tool [serp-overlap](https://github.com/LucasFerrazSEO/serp-overlap) does the comparison.

A real case from the [map of this subject](../../examples/topical-map-topic/README.md): "topical map seo" and "topical map template" shared 3 URLs on 2026-12-22, a number in the middle. What decided was the goal. Who looks for a template is learning to build a map, so the template became a section of the guide.

## Why not create one page per variation

Google says that creating separate content for every variation of a search, primarily to manipulate rankings or AI responses, violates its policy on scaled content abuse ([EV-02](../../data/EVIDENCE.md#ev-02)). The policy looks at the purpose and at the value to the reader, not at a number of pages ([EV-03](../../data/EVIDENCE.md#ev-03)).

Query fan-out does not change this. The list of queries that an AI system generates varies between runs ([EV-14](../../data/EVIDENCE.md#ev-14)), so it works as a source of questions, not as a list of URLs.

## Why not put everything on one page either

One study of ChatGPT found that, among pages highly relevant to the query, those covering 26% to 50% of the subtopics were cited slightly more often than those covering all of them ([EV-11](../../data/EVIDENCE.md#ev-11)). It is a correlation from a single product. It gives no support to the idea that a page has to cover everything.

## Write the reason down

Six months later, someone will suggest the same page again. The field `reason` answers for you.

| Weak reason | Useful reason |
|---|---|
| Low volume | The clinic has no office in that city, so the page would repeat the main one |
| Not a priority | The price is part of the treatment decision and there is one price table |
| Similar to another page | The page repeats the emergency page and changes only the day of the week |

The validator demands a reason for `merge`, `section` and `skip`, and a target page for the first two (rule TM04).

## Common mistakes

- **Deciding by volume alone:** a question with few searches may be the one that reception answers every day;
- **splitting by word instead of goal:** singular and plural, word order and synonyms rarely ask for another page;
- **creating a page per city without being there:** the page has nothing local to say;
- **keeping two old pages because both get visits:** check which queries bring each one before merging.

## Next step

With the decisions taken, the next chapter organizes the pages that remained and the links between them.
