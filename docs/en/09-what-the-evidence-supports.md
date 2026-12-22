[Contents](README.md) · [Previous](08-measurement-and-maintenance.md)

# What the evidence supports

The evidence supports planning pages by purpose, linking them and avoiding one page per variation of a search. It does not support a topical authority score, an ideal number of pages or a guarantee of citation. This chapter goes through the [evidence table](../../data/EVIDENCE.md) and says what each group of sources can carry.

## What Google says

These entries come from Google's own documentation, so they carry the most weight here. They are also short on numbers.

- **Fan-out exists:** AI Overviews and AI Mode use a set of related queries to fetch more results, and the queries of each answer are not published ([EV-01](../../data/EVIDENCE.md#ev-01));
- **Variations are not a plan:** creating separate content for each variation, primarily to manipulate rankings or AI responses, violates a policy ([EV-02](../../data/EVIDENCE.md#ev-02)), and no page count defines the abuse ([EV-03](../../data/EVIDENCE.md#ev-03));
- **Similar local pages need a use:** doorway abuse is creating pages for similar queries that are less useful than the page they lead to, and having pages for several cities is not abuse in itself ([EV-17](../../data/EVIDENCE.md#ev-17));
- **Focus is a question:** the self-assessment asks whether the site has a primary purpose or focus, and this is not a metric ([EV-04](../../data/EVIDENCE.md#ev-04));
- **Links matter for every page:** each page you care about should have a link from another page of the site, and there is no ideal number of links ([EV-05](../../data/EVIDENCE.md#ev-05)).

## What patents and the leak show

A patent shows what a company protected. A leaked document shows that a field existed. Neither one shows what runs today.

| Source | What it shows | What it does not show |
|---|---|---|
| Patent on query variants ([EV-07](../../data/EVIDENCE.md#ev-07)) | A trained model can generate variants of a query at run time | That this method produces the fan-out of AI Mode |
| Application on search sessions ([EV-08](../../data/EVIDENCE.md#ev-08)) | A session can keep the state of the user across turns of a chat | That the product works this way |
| Leaked documentation ([EV-09](../../data/EVIDENCE.md#ev-09)) | Attributes called `siteFocusScore` and `siteRadius` exist | Whether, where or with what weight they are used |

## What the vendor studies measured

Every study in the table was published by a company with a related product. That does not make the data wrong, but it is a reason to read the limits first.

| Study | What was compared | Result |
|---|---|---|
| [EV-12](../../data/EVIDENCE.md#ev-12) | Retrieval position and citation in ChatGPT | 58.4% cited in the first position, 14.2% in the tenth |
| [EV-13](../../data/EVIDENCE.md#ev-13) | Pages that rank for the main query and at least one fan-out query, against the main query alone | 161% more likely to be cited in AI Overviews |
| [EV-14](../../data/EVIDENCE.md#ev-14) | Fan-out queries across repeated runs in Gemini | About 27% stayed the same |
| [EV-15](../../data/EVIDENCE.md#ev-15) | Pages cited in AI Overviews and the top 10 for the same query | 38% are also in the top 10 |

EV-12, EV-13 and EV-15 show things that happen together. A page that ranks for more queries may also be better, older or better known, and the studies do not separate these reasons.

## Site coverage and page coverage

Two studies look as if they disagree. One associates broad coverage with more citations. The other finds that covering everything does not come out ahead. They measure different units.

| | [EV-10](../../data/EVIDENCE.md#ev-10) | [EV-11](../../data/EVIDENCE.md#ev-11) |
|---|---|---|
| Unit | The site | The page |
| Question | Do sites that rank for more topics of a map receive more AI citations? | Among pages highly relevant to the query, does covering more subtopics go with more citations? |
| Result | Correlations of 0.51 in AI Overviews, 0.48 in AI Mode, 0.36 in Gemini and 0.33 in ChatGPT | 38.2% cited with 26% to 50% of the subtopics, 34.0% cited with 100% |
| Systems | Four | ChatGPT only |
| Main limit | It does not show cause, and the publisher sells topical map software | One product, usually only two subtopics per query, and the publisher sells content software |

A site can cover a whole subject with pages that each cover a part of it. Both results are possible at the same time.

From there comes the advice that runs through this guide, which is to distribute the coverage among focused pages. **This is an interpretation of this repository.** It joins two correlations measured by different companies, with different samples and different units. No study in the table tested the combination.

The page study is also narrower than its usual summary. In it, 88.6% of the queries generated exactly two fan-out queries, so covering all of them usually meant answering two questions. It does not show that long guides lose citations.

Two other explanations remain open. Known brands may rank for more topics and be cited more for being known. And the difference between 38.2% and 34.0% is small, so it does not justify cutting content that readers use.

Focused pages also have a practical side that does not depend on these numbers. The owner query stays clear, and each fact has one place to be updated.

## Short answers to common claims

### Does Google have a topical authority score?

Google has not published one. It described a system called topic authority, used for newsy queries in specialized areas, and the text is about news publications ([EV-06](../../data/EVIDENCE.md#ev-06)).

### Does covering the whole fan-out help?

There is no evidence here that it helps. In the study by page, full coverage did not have the highest citation rate ([EV-11](../../data/EVIDENCE.md#ev-11)). The list itself also changes between runs ([EV-14](../../data/EVIDENCE.md#ev-14)), so there is no stable whole to cover.

### Does a site need a certain number of pages?

No source in the table gives a number. The map gives the number for your case, after the topics that became sections or stayed out.

### Does ranking on Google guarantee a citation?

No. In one study, 38% of the pages cited in AI Overviews were also in the top 10 for the same query ([EV-15](../../data/EVIDENCE.md#ev-15)). The remaining ones came from outside it.

### Is source context a Google concept?

No. It is a working concept from a practitioner, based on case studies without a control group ([EV-16](../../data/EVIDENCE.md#ev-16)). This repository uses it because it helps to say no to a topic.

## What nobody outside these companies knows yet

- **Weights:** whether a measure of focus takes part in ranking, and how much;
- **Real fan-out:** which queries were generated for a given answer;
- **Cause:** whether adding the missing topics to a site raises its citations, all else being equal;
- **Transfer:** whether a result measured in ChatGPT is valid in Gemini or AI Mode;
- **Duration:** how long a pattern seen in 2026 will last.

A test on your own site is worth more than a borrowed average. Change one group of pages, keep a similar group as it is, record the date and repeat the measurement.

If you know a source that corrects an entry of the table, open an issue with the link.
