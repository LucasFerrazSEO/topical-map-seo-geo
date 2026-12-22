# Topical map example for an online store

Morning Ridge Coffee Gear is a fictional store that sells espresso machines, grinders and whole bean coffee for home use in the United States. The brand Brunavo and its machines are fictional too. The map has 14 topics and 11 of them are pages.

| File | Use |
|---|---|
| [`map.json`](map.json) | The full map |
| [`map.csv`](map.csv) | The same nodes for a spreadsheet |
| [`diagram.md`](diagram.md) | Diagram and outline |

## The starting point

A store has many more URLs than a map should list. This one covers seven existing pages: the home page, three categories and three product pages. Each product page stands for a kind of product: one on sale, one color variant and one discontinued model. The decision taken for each kind applies to the rest of the catalog.

The team had asked for a page for each filter of the store, by color, price and size. It also wanted to delete the pages of discontinued machines.

## Three topics that did not become pages

### Red espresso machines

**Decision:** skip.

Color is a filter. It helps a shopper who is already in the category, but a page would show the same machines with nothing new to say. The filter keeps working in the store and stays out of the plan. Google says that separate content for every variation of a search, created primarily to manipulate rankings or AI responses, violates its policy on scaled content abuse ([EV-02](../../data/EVIDENCE.md#ev-02)).

### Brunavo 58 in white

**Decision:** merge into the Brunavo 58 page.

It is the same machine at the same price. With two pages, the reviews are split and the stock appears in two places. The color becomes an option of the main product page and the old URL is redirected.

### Decaf whole bean coffee

**Decision:** section of the whole bean coffee page.

The search has its own goal, so this topic could be a category in another store. Here there are only two decaf coffees, and a category with two items gives no choice. The catalog decides, and the decision is reviewed when the range grows.

## Before and after

| | Before | After |
|---|---|---|
| Pages in the map | 7 | 11 |
| Existing pages kept, improved and merged | | 1, 5 and 1 |
| New pages | | 5 |
| Filters that became a page | None | One, for small counters |
| Discontinued machine | A buy button that does not work | Manual, compatible parts and the replacement model |
| Help before the purchase | None | A buying guide and a comparison |
| Help after the purchase | Answers by email | Grind size and descaling |

## When does a filter deserve a page?

A filter deserves a page when it changes the choice, several products meet it and the store has something to add. "Small counters" passes the three tests, because the team measured the space that each machine takes in use. "Red" fails the first and the last.

## What to copy from this map

- **Category and guide with different jobs:** the category compares models in stock, and the guide helps to discard entire types before that;
- **Discontinued does not mean useless:** the page stays while owners need the manual and the parts, and it receives a link from the new model, since every page you care about should have a link from at least one other page of the site ([EV-05](../../data/EVIDENCE.md#ev-05));
- **One guide for a shared task:** descaling is explained once, and the product pages link to it;
- **Data from the store on the product page:** heating time, noise and reasons for return are things that the text of the manufacturer does not have.

## Check it

```
python -m topicalmap validate examples/online-store/map.json --strict
```
