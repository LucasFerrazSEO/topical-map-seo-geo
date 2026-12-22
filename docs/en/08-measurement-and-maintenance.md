[Contents](README.md) · [Previous](07-priority-and-publishing.md) · [Next](09-what-the-evidence-supports.md)

# Measurement and maintenance

A topical map is maintained by comparing it with what Google Search Console shows, correcting the decisions that failed and saving each version. The command `coverage` makes the first comparison, and `diff` shows what changed between two versions.

## Compare the map with Search Console

1. In Search Console, open the performance report, choose a period and export the queries;
2. unzip the file and keep the CSV with the queries;
3. run the command in the folder of this repository.

```
python -m topicalmap coverage map.json --gsc search-console.csv
```

The CSV needs a query column and an impressions column. The command recognizes the headers in English, Portuguese and Spanish. A page column is optional and enables one more list. To have query and page on the same row, export the data through the Search Console API with both dimensions.

To try it with the [dental clinic](../../examples/dental-clinic/README.md), save this as `search-console.csv`. The numbers were made up to demonstrate the command.

```csv
Query,Page,Clicks,Impressions
teeth whitening austin,https://www.example.com/teeth-whitening/,9,310
teeth whitening austin,https://www.example.com/dentist-open-saturday/,0,85
emergency dentist austin,https://www.example.com/dentist-open-saturday/,2,140
dentist in round rock,https://www.example.com/contact/,0,35
teeth cleaning austin,https://www.example.com/services/,3,75
```

```
python -m topicalmap coverage examples/dental-clinic/map.json --gsc search-console.csv
```

## Read each list of the report

| List | What it shows here | What to do |
|---|---|---|
| Pages with impressions | `teeth-whitening` and `emergency-dentist` | Read which queries bring each page and compare them with `questions` |
| Pages without impressions | 8 pages, most of them still planned | Ignore the planned ones. For a published page, check indexing and links first |
| Queries outside the map | "teeth cleaning austin" and "dentist in round rock" | Take each one through the five questions of [chapter 4](04-page-section-or-nothing.md) |
| Queries where another URL appears | "teeth whitening austin", shown with the Saturday page | Investigate, as explained in the next section |

Four details avoid wrong readings.

- **Match:** queries match by exact text, ignoring case, accents and punctuation, so a synonym that is not in `query_network` appears outside the map;
- **Decided topics:** "dentist in round rock" is in the map with the decision `skip`, and it still appears outside the map because the command only looks at pages;
- **Sections:** put the query of a section in the `query_network` of the page that contains it, and its impressions count for that page;
- **Absence:** Search Console leaves out queries made by few people ([EV-18](../../data/EVIDENCE.md#ev-18)), so a query that is missing is not proof of zero.

The option `--min-impressions` changes the cut of the last two lists, which starts at 10. The option `--format json` returns the same data for a script.

## Confirm cannibalization before acting

Cannibalization is two pages of the same site competing for the same query. You can only see it with the query and the page on the same row. A list of queries does not say which page appeared, and a list of pages does not say for which query.

When another URL appears for a query, ask in this order.

1. Does the other page appear for this query in more than one period?
2. Do the two pages answer the same question, for the same goal?
3. Is the page that appears worse for the reader than the planned one?

If the three answers are yes, act. If only the first is yes, the site may simply have two useful pages for one query, and you can leave them alone.

## When to merge pages

Merge when two pages answer the same question and one of them can hold the useful content of both. Low traffic alone is not a reason.

1. Choose the page that stays, looking at links, queries and the fit with the owner query;
2. move to it what only the other page has;
3. redirect the old URL to it;
4. update the internal links;
5. in the map, change the old node to `merge` and fill in `target` and `reason`.

Keep the merged node in the file. It prevents someone from suggesting the same page next year.

## Compare two versions of the map

Save a copy before each review, or use the history of Git. Then compare.

```
python -m topicalmap diff map-before.json map.json
```

This is the output after the clinic published the emergency page and added a page about teeth cleaning.

```
added    teeth-cleaning
changed  emergency-dentist
           status: "planned" -> "published"
           url: null -> "/emergency-dentist/"
```

The command compares nodes by `id`. If you rename an id, it appears as one node removed and one added. Changes in the `map` header are not listed.

## A routine for 30 and 90 days

These intervals are a working habit, with no official source behind them. Adapt them to how often the site changes.

**Every 30 days:**

- update `status` and `url`;
- run `validate` and `coverage`;
- decide the new queries that belong to the business;
- check whether the published pages receive links from the current group.

**Every 90 days:**

- compare the versions with `diff` and read the reasons again;
- look for merges, with query and page together;
- review `source_context` and `out_of_scope` if the business changed;
- update prices, dates and other facts stated in `attributes`;
- repeat the measurement in AI systems.

## Measure citation in AI with several runs

One answer proves little, because the queries behind it change. A study found that only about 27% of fan-out queries stayed the same across repeated runs of a prompt in Gemini ([EV-14](../../data/EVIDENCE.md#ev-14)).

Use fixed questions, clean sessions and several runs in each system. Record whether the brand was mentioned, whether the page was cited and the date. The [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol) describes the prompts, the rounds and the formulas.

In the map, a result like this enters `metrics` with its source, its date and the origin `measured`. Rule TM03 refuses a number without them.

## Common mistakes

- **Creating a page for each query outside the map:** many of them belong to a page that already exists;
- **calling it cannibalization because two titles look alike:** titles do not show which page appears;
- **deleting a skipped topic from the file:** the reason disappears with it;
- **comparing periods of different lengths:** use the same number of days, and note events such as holidays;
- **concluding from one AI answer:** repeat it before writing it down as a result.

## Next step

You now have the full cycle. The last chapter shows how far the evidence behind it goes.
