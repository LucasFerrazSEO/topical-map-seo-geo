# Topical map example for an employment law firm

Marlow Pike Employment Law is a fictional firm with one office in Chicago. It represents workers and never employers. The map has 14 topics and 9 of them are pages. It plans pages and gives no legal information, so no deadline, amount or rule of law appears here.

| File | Use |
|---|---|
| [`map.json`](map.json) | The full map |
| [`map.csv`](map.csv) | The same nodes for a spreadsheet |
| [`diagram.md`](diagram.md) | Diagram and outline |

## The starting point

The firm has four pages: the home page, wrongful termination, unpaid overtime and an old blog post about being fired for no reason. The home page does not say which side the firm represents. The partners asked for a page for each type of discrimination, a settlement calculator and a table of legal deadlines.

The main difficulty of this sector is vocabulary. A worker describes an event, such as "fired after reporting harassment". A lawyer uses a name, such as "retaliation". The map has to connect the two without creating one page for each.

## Three topics that did not become pages

### Fired after reporting harassment

**Decision:** section of the retaliation page.

The worker and the lawyer are talking about the same problem. The owner query of the page uses the legal name, and the section opens with the words of the worker. A reader who arrives without knowing the term learns it there.

### Deadlines to file a claim

**Decision:** section of the page about the first consultation.

The answer depends on the type of claim and on the dates of each case. A reader could take a general table as a personal answer and give up, or wait too long. The section says to ask an attorney now and lists the dates to have at hand.

### Settlement calculator

**Decision:** skip.

A form cannot weigh the facts of a case, and its result would look like a promise. The question behind the search still gets an answer. The wrongful termination page explains which facts change what a case may be worth.

The other two are the old blog post, merged into the wrongful termination page, and age discrimination, a section until the firm has its own cases to describe.

## Before and after

| | Before | After |
|---|---|---|
| Pages | 4 | 9 |
| Existing pages kept, improved and merged | | 1, 2 and 1 |
| New pages | | 6 |
| Side the firm represents | Not stated | Stated on the home page |
| Wrongful termination | A practice page and a blog post | One page |
| Worker who still has the job | One page, about overtime | Overtime, pregnancy and what to write down |
| Cost and confidentiality of the first call | Nowhere | One page that every practice page links to |

## What to copy from this map

- **Two vocabularies, one page:** use the legal name in the owner query and the words of the client in the query network and in the questions;
- **Split by moment:** pregnancy has a page because the reader still has the job and needs other steps, while age discrimination would repeat the general page;
- **Risk as a reason:** a topic can stay out because a general answer may harm the reader, even when people search for it;
- **Whom you do not serve:** pages for employers are in `out_of_scope`, because they would contradict the source context.

## Check it

```
python -m topicalmap validate examples/law-firm/map.json --strict
```
