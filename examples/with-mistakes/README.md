# Topical map example with mistakes on purpose

This map of a fictional bike shop in Portland, Oregon breaks rules TM01 to TM12, so you can see what the validator says about each one. It has 5 topics and 4 of them are pages. Do not use it as a model.

| File | Use |
|---|---|
| [`map.json`](map.json) | The map with the mistakes |
| [`map.csv`](map.csv) | The same nodes for a spreadsheet |
| [`diagram.md`](diagram.md) | Diagram and outline |

## Run it

```
python -m topicalmap validate examples/with-mistakes/map.json
```

The command ends with exit code 1 on purpose. It finds 7 errors and 9 warnings. An error always gives exit code 1. A warning does so when you add `--strict`.

## Each mistake and how to fix it

| Rule | Level | The mistake in this map | How to fix it |
|---|---|---|---|
| TM01 | Error | `city-bikes` and `commuter-bikes` own the same query. Capital letters do not make it a different one | Merge the two pages, or give the second one a query with another goal |
| TM02 | Error | `flat-tire` and `flat-tire-road` have the parent `repairs`, which is not in the file | Add the repairs page, or point to a parent that exists |
| TM03 | Error | The metric of `city-bikes` says 1000 monthly searches with no source and no date | Add the source and the date, or delete the number |
| TM04 | Error | `bike-insurance` is a `skip` with no reason | Write why it stays out, such as "The shop does not sell insurance" |
| TM05 | Error | `city-bikes` links to `bike-insurance`, which is not a page | Remove the link, or change the decision about the topic |
| TM06 | Warning | No page links to `flat-tire` or `flat-tire-road` | Link to them from the parent page |
| TM07 | Warning | The two flat tire pages are in the outer section and lead to no core page | Link to the page of the repair service |
| TM08 | Warning | `commuter-bikes` is a new page with `unique_input` empty | Say what the shop can add. If there is nothing, the page should not be created |
| TM09 | Warning | "fix flat bike tire" and "fix flat road bike tire" share 80% of their words | Read the results of both queries. If the goal is the same, one becomes a section |
| TM10 | Warning | `out_of_scope` is empty | List the subjects that people will suggest and that the shop will refuse |
| TM11 | Warning | `city-bikes` and `flat-tire` both list the query "commuter bicycle" | Leave it on the page that answers it, which is the one about bikes |
| TM12 | Warning | `flat-tire` lists no question | Write the questions that customers ask at the counter |

## Where to start

Start with the structure, because one decision can clear several messages. In this map, three changes remove 9 of the 16 findings.

1. **Add the repairs page:** link it to `flat-tire`, and link `flat-tire` back to it. This clears TM02 for both pages, and clears TM06 and TM07 for `flat-tire`;
2. **turn `flat-tire-road` into a section of `flat-tire`:** this clears TM09 and what was left of TM06 and TM07;
3. **merge `commuter-bikes` into `city-bikes`:** this clears TM01 and TM08.

The other seven findings are small corrections of one field each.

## What the validator does not see

The validator checks the file. It cannot tell whether a reason is true, whether a source says what the map claims or whether a page is worth writing. A map with zero findings still needs a person who knows the business to read it.
