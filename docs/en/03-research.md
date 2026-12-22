[Contents](README.md) · [Previous](02-before-the-map.md) · [Next](04-page-section-or-nothing.md)

# Research

Start with what the business sells and what customers ask, then use search data to confirm, correct and complete that list. The order matters because the first sources speak about your business and the last ones speak about everybody.

At this stage you collect candidates. The decision about pages comes in the [next chapter](04-page-section-or-nothing.md).

## Six sources in order of confidence

| # | Source | What it tells you | What it does not tell you |
|---|---|---|---|
| 1 | What the business sells | Which topics can bring revenue | How people search for them |
| 2 | Real questions from customers | The doubts that delay a purchase, in the words people use | How many others have the same doubt |
| 3 | Search Console | Queries for which the site already appears | Topics the site has never covered |
| 4 | Search results | The kind of page shown for a query | Whether your business should compete there |
| 5 | Competing sites | Topics you may have forgotten | Whether those pages work, or why they exist |
| 6 | Observed fan-out queries | Related questions generated during an AI search | A stable list of topics |

Confidence here means how much the source helps to say whether the topic belongs in this map. It is a working order suggested by this repository, so adapt it if your case asks for it.

## What to write down from each source

### What the business sells

List every product, service and place served, in the words of the invoice. Add the margin or the importance as high, medium or low. Ask which services the company wants to stop selling, since they should not get new pages.

### Real questions from customers

Read messages, emails, call notes and reviews. Talk to who answers the phone. Copy the question as it was asked, with the month and the channel, and remove names and personal details.

"Will it shrink?" is better material than "wool rug washing benefits". The first is a question with a worried person behind it.

### Search Console

Export the queries with impressions and the page that received each one. Look for three things.

- **Queries without a proper page:** the site appears, but the page talks about something else;
- **one query on several URLs:** a sign to investigate, because two pages may be competing;
- **words you had not used:** customers may use another name for your service.

If you already have a map, the tool can compare it with the export.

```
python -m topicalmap coverage map.json --gsc queries.csv
```

### Search results

Search for each important query in the place and language of your market. Record the date, the place, the device and the kind of page that appears, such as a service page, a guide, a list, a video or a store. If you sell a service and the page shows only definitions, the person is probably still learning.

### Competing sites

Open the menu, the service pages and the sitemap of a few sites that serve the same audience. Write the topic, never the text. Next to each topic, note what your business could say about it. A competitor may have a different source context, or a page that nobody has reviewed for years.

### Observed fan-out queries

Google says that AI Overviews and AI Mode use query fan-out, a set of related queries that the model generates to fetch more results ([EV-01](../../data/EVIDENCE.md#ev-01)). Google does not publish the queries generated for each answer.

If the tool or API you use shows the searches it ran, record the prompt, the product, the date and the run. Repeat the same prompt a few times. In one study made with Gemini, only about 27% of the fan-out queries stayed consistent across repeated runs ([EV-14](../../data/EVIDENCE.md#ev-14)). One run is a snapshot.

Use what repeats as a source of questions. Most of them will be sections or paragraphs of pages you already planned.

## How to record a number

Every number in the map needs a source, a date and an origin. Without them, nobody can tell a measurement from a guess, and the validator rejects the file (rule TM03).

| `origin` | Use it when | Example |
|---|---|---|
| `measured` | You read the value at the source | Impressions read in your own Search Console |
| `derived` | You calculated it from other values | URLs shared by two results pages |
| `claimed` | Someone else states it and you could not check it | Search volume estimated by a keyword tool |

This is a real entry from the [map of this subject](../../examples/topical-map-topic/map.json).

```json
{
  "name": "URLs shared with topical map seo",
  "value": 3,
  "source": "Comparison of the organic results of Google United States, read through SerpApi",
  "date": "2026-12-22",
  "origin": "derived"
}
```

A good source lets another person repeat the reading. "Google" is vague. "Organic results of Google United States" with a date is enough to try again.

If you have no number, leave `metrics` out. An empty field is honest, and the decision can rest on the reason.

## Is a list of topics written by AI good enough?

No, a list written by AI is a set of hypotheses to check. The assistant can suggest names and questions you forgot, but it does not know your invoices, your refusals or your calls.

Before a suggested topic enters the map, find it in at least one of the six sources above. Three questions help.

1. Does the business sell it, or does it help someone buy?
2. Did a customer ask it, or does the site already appear for it?
3. Do the search results of this market show pages about it?

If none of the three gives a yes, leave it out. Never copy a search volume from an AI answer without the source, because you cannot give it a date or an origin.

## Common mistakes

- **Starting with the keyword tool:** you get what everyone else gets, before knowing what is yours;
- **mixing countries:** results read in one market do not describe another;
- **collecting without a date:** six months later you will not know what is still valid;
- **turning each fan-out query into a page:** Google treats separate content for every variation, made primarily to manipulate rankings or AI responses, as scaled content abuse ([EV-02](../../data/EVIDENCE.md#ev-02));
- **never stopping:** when a new source only repeats what you have, move on to the decisions.

## Next step

You now have a long list with sources. The next chapter reduces it with five questions that turn each topic into a page, a section or nothing.
