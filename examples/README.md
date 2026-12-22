# Topical map examples

Eight maps in the same format. Six belong to fictional businesses, one is the real map of this subject and one is wrong on purpose.

| Example | Site | What it teaches |
|---|---|---|
| [dental-clinic](dental-clinic/README.md) | Local clinic with one office | When a price, an opening day or a nearby city does not deserve a page |
| [law-firm](law-firm/README.md) | Employment law firm on the side of the worker | How to plan pages for people who have a problem and do not know its legal name |
| [online-store](online-store/README.md) | Store of espresso machines and coffee | How to treat categories, filters and discontinued products |
| [saas](saas/README.md) | Scheduling software for yoga studios | How to separate features, integrations and comparisons |
| [b2b-manufacturer](b2b-manufacturer/README.md) | Factory of process pumps that sells by quotation | How to divide product line, application, datasheet and spare parts |
| [content-publisher](content-publisher/README.md) | Gardening magazine with subscriptions and ads | What to do with seasonal topics, news and old articles that repeat each other |
| [topical-map-topic](topical-map-topic/README.md) | This repository, a real map | How to use measured overlap, including a borderline number |
| [with-mistakes](with-mistakes/README.md) | Fictional bike shop | What each validation rule finds and how to fix it |

## How to choose one

Pick the example with the closest way of earning money. The subject matters less. A plumber learns more from the dental clinic than from the manufacturer, because both serve one area and receive bookings.

Do not copy the list of pages. Copy the way each reason is written, then answer the same questions about your own business.

## What is in each folder

- **`map.json`:** the full map, in the [format of the specification](../spec/topical-map.schema.json);
- **`map.csv`:** the same nodes for a spreadsheet;
- **`diagram.md`:** diagram and outline;
- **`README.md`:** the decisions explained.

The fictional maps have no search volume, because nobody measured those numbers. The map with mistakes has one without a source, and that is one of its mistakes.

## Check a map

```
python -m topicalmap validate examples/dental-clinic/map.json --strict
```

Change the folder name to check another one. The map in `with-mistakes` ends with exit code 1 on purpose.
