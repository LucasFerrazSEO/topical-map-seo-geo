# Topical map example for a B2B manufacturer

Ostrander Vale Pumps is a fictional factory in the United States. It makes process pumps and sells them by quotation to food plants and chemical plants. The map has 14 topics and 10 of them are pages. No search volume appears here, because a teaching example should not carry numbers that nobody measured.

| File | Use |
|---|---|
| [`map.json`](map.json) | The full map |
| [`map.csv`](map.csv) | The same nodes for a spreadsheet |
| [`diagram.md`](diagram.md) | Diagram and outline |

## The starting point

The factory has five pages: the home page, two product pages, an old page about stainless steel pumps and a quote form. The rest is in PDF files. The sales team asked for one page per model, one per liquid and one per datasheet. The map answers with three kinds of page that serve three moments of the same purchase.

| Page | What the visitor knows | Example in the map |
|---|---|---|
| Product line | The type of pump | Sanitary centrifugal pumps |
| Application | The liquid in the tank, and not the type of pump | Pumps for sauces and thick food products |
| Spare parts | The serial number of a pump already installed | Spare parts for Ostrander Vale pumps |

## Four topics that did not become pages

### Series S datasheet

**Decision:** section of the sanitary centrifugal pumps page.

Who looks for a datasheet has already found the model and wants its numbers. The numbers go in a table on the product page, and the PDF stays there as a download. An engineer can then compare models without opening a file for each one.

### Stainless steel pumps

**Decision:** merge into the sanitary centrifugal pumps page.

The old page shows the same pumps sorted by material. The factory redirects it and states the steel grade in the table of the product page.

### Pumps for mayonnaise

**Decision:** section of the page about sauces and thick products.

The pump and the checks are the same. The one difference is the care with shear, which fits in one block. Sulfuric acid got the opposite decision, because concentration and temperature change the material of the pump.

### Glossary of pump terms

**Decision:** skip.

A definition is useful next to the task that needs it. NPSH has a page of its own because the engineer has a calculation to do, with a worked example. The other terms are explained where they appear.

## The name the buyer uses

The factory calls its food line "Series S", and the old page had that as its title. A new buyer writes "sanitary centrifugal pump" in the specification. The page keeps its URL and changes its title, and the model name goes on working for current customers inside the text.

## Before and after

| | Before | After |
|---|---|---|
| Pages | 5 | 10 |
| Technical data | In PDF files | In tables on the product pages, with the PDF as a download |
| Buyer who knows the liquid and not the pump | No page | Two application pages |
| Customer with a stopped pump | Same path as a new buyer | A spare parts page that starts with the serial number |
| Quote form | Name and email | A list of the data to prepare and of what changes the price |

## What to copy from this map

- An application becomes a page when the liquid changes the decision, and a section when it does not;
- the site has no price list, so the quote page answers the price question by explaining what changes it;
- the spare parts page receives a link from the home page, because Google says that every page you care about should have a link from at least one other page of the site ([EV-05](../../data/EVIDENCE.md#ev-05));
- the compatibility chart covers the materials the factory builds with, which a generic chart does not do.

## Check it

```
python -m topicalmap validate examples/b2b-manufacturer/map.json --strict
```
