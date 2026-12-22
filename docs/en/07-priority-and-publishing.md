[Contents](README.md) · [Previous](06-geo-layer.md) · [Next](08-measurement-and-maintenance.md)

# Priority and publishing

Publish first the pages that are close to the revenue of the business and that you can already write with information of your own. The other pages follow in small groups, each group already linked when it goes live.

There is no scoring formula in this repository. A formula with weights looks precise, but someone chose the weights. A short conversation with the owner of the business, written down in the map, is easier to check.

## Four questions that set the order

| # | Question | Where the answer goes |
|---|---|---|
| 1 | If this page works, does the business earn from it directly? | `business_value` |
| 2 | Does another page depend on this one to make sense? | `priority` |
| 3 | Do we have the unique input today, or does someone still have to produce it? | `priority` and `unique_input` |
| 4 | How much work is it? | `priority` |

### Business value

Use `high` for a page that sells or books, `medium` for one that helps the reader decide and `low` for one that helps without a direct path to revenue. Low is not a synonym of useless. In the [dental clinic](../../examples/dental-clinic/README.md), the page about care after an extraction has low value and priority 2, because patients call to ask about it and the text already exists on paper.

### Dependency

Some pages only work after others. A comparison between implants and bridges sends the reader to the implants page, so the implants page comes before it or together with it. A payment page that every treatment links to also comes early.

### Own information available

A page whose unique input is ready can start today. If the page depends on photos, a price table or an interview, set the date of that task before setting the date of the page. Without the input, the draft will repeat what the current results already say.

### Effort

Between two pages with similar value, start with the one that takes less work. An existing page with the decision `improve` often fits here, because its URL already exists and it may already have readers.

## How to fill the fields

| Field | Values | How to use it |
|---|---|---|
| `priority` | 1 to 5 | 1 is first. Several pages can share a number |
| `business_value` | `high`, `medium`, `low` | It describes the business, and it changes only when the business changes |
| `status` | `planned`, `briefed`, `drafted`, `published` | It describes the work, and it changes every week |

Keep value and priority apart. The emergency page and the clear aligners page of the clinic both have high value. The first has priority 1 and the second has priority 2, because the clinic has to correct its opening hours before anything else.

```json
{
  "id": "after-extraction",
  "business_value": "low",
  "priority": 2,
  "status": "planned"
}
```

If most of the pages have priority 1, the order has not been decided yet. The validator does not check this.

## Publish in groups that are already linked

A group is a set of pages in which every page has a path in and a path out on the day it goes live. Google says that every page you care about should have a link from at least one other page of your site ([EV-05](../../data/EVIDENCE.md#ev-05)). Publishing in groups makes this easier to respect.

A first group for the clinic would have these four pages.

1. the home page, improved, with links to the new pages;
2. the implants page;
3. the emergency page, with the old Saturday page redirected to it;
4. the insurance and payment page.

The aligners page and the support pages come in the next groups, each support page together with the page it leads to or after it.

Before publishing a group, check four things.

- **Path in:** at least one published page links to each new page;
- **Path out:** no link points to a page that is not online yet, and that link enters when the page is published;
- **Merges:** the old URL redirects to the page that absorbed its content;
- **Map:** `status` and `url` are up to date.

The validator checks the links between nodes of the map, but it does not know what is online. A link to a page that is still `planned` passes, so the second item has to be checked by a person.

## Why not publish hundreds of pages at once

Google does not give a page count that turns a site into a problem. Its policy on scaled content abuse talks about many pages generated for the primary purpose of manipulating rankings and not helping users, no matter how they are created ([EV-03](../../data/EVIDENCE.md#ev-03)). Creating separate content for every variation of a search with that purpose, fan-out queries included, falls under the same policy ([EV-02](../../data/EVIDENCE.md#ev-02)).

Purpose decides, then. A catalog with hundreds of real products can need hundreds of pages. A clinic with one office and hundreds of pages about nearby cities has a different explanation to give.

Even when every page is legitimate, small groups have practical advantages.

- **Review:** one person can read ten pages with attention;
- **Learning:** the questions that the first group did not answer improve the next one;
- **Correction:** an error in the template appears in ten pages and is fixed in ten pages;
- **Measurement:** with fewer changes on the same day, it is easier to know what you are looking at.

## Common mistakes

- **Ordering by search volume alone:** the page with more searches may bring people who will never buy;
- **starting with the support pages because they are easier to write:** they have nowhere to send the reader;
- **publishing a group and linking later:** the later date rarely comes;
- **leaving `improve` for the end:** the current pages stay weak while the new ones go live;
- **changing the priority without saying why:** use the `reason` field, and the next version of the map keeps the explanation.

## Next step

With the first group online, the map starts to receive data. The next chapter shows what to read and when.
