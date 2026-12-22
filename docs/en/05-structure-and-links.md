[Contents](README.md) · [Previous](04-page-section-or-nothing.md) · [Next](06-geo-layer.md)

# Structure and links

Give each page a role, a parent and one query to own, then link pages when the reader has a reason to move from one to the other. That is the whole structure. The rest of this chapter explains each choice.

The examples continue with Northside Rug Care, the fictional company from [chapter 2](02-before-the-map.md).

## Role in the hierarchy

The field `type` says how broad the page is.

| Type | Role | Example |
|---|---|---|
| `pillar` | Presents the main subject and leads to its parts | Rug cleaning in Chicago |
| `cluster` | Covers one part that has its own decision | Wool rug cleaning |
| `support` | Answers one narrower question | Red wine stain on a wool rug |

A small map can have a single pillar. Three levels are what the format offers, and a level with one page in it may be unnecessary.

## Core and outer

The field `section` says what the page does for the business. The core section holds the products, services and comparisons that carry it. The outer section holds the pages that support the core and lead the reader back to it.

The two fields are independent. A `support` page can be core. "Insurance and payment", in the [dental clinic](../../examples/dental-clinic/README.md), is narrow and helps to close the booking.

If the outer section grows much faster than the core, review the header. The site may be writing for people it cannot serve.

## Parent

The field `parent` points to the page directly above. To choose it, ask where the reader would go to take a step back.

A page has one parent. When two seem possible, choose the one closest to the goal of the reader and use a link for the other. The pillar has no parent, so its value is `null`.

The parent describes the map. It does not have to match the folders of the URL.

## One owner query per page

The owner query is the one query that a page owns on the site. The query network lists the others that the same page answers. No query should appear in two pages.

This gives the team a simple test. When someone suggests a page, look for its query in the map. If it already has an owner, the suggestion becomes an improvement to that page.

## Links with a reason

Each item in `links_to` has a destination and a reason. Write the reason from the point of view of the reader.

| Weak reason | Useful reason |
|---|---|
| SEO | The stain did not come out and the reader needs the workshop |
| Related content | Payment decides this treatment |
| To pass strength | The reader is still comparing two solutions |

The reason also helps to write the anchor text and to place the link. If the reader needs the workshop after trying to clean the stain, the link goes right after the instructions.

Google recommends that every page you care about have a link from at least one other page of the site, and states that there is no ideal number of links ([EV-05](../../data/EVIDENCE.md#ev-05)). A page that receives none is an orphan. The parent field is not a link, so a page can have a parent and still be an orphan.

## Bridges between topics

A contextual bridge is the idea that connects two topics and justifies a link between them. You need one when the pages belong to different branches.

Suppose that the company also has a page about moths. The bridge between "moths in wool rugs" and "rug repair" is the hole that the moths leave. The sentence that carries the link writes itself.

If the only connection you can find is that both pages are on the same site, there is no bridge. Leave the link out.

## A small map

The solid arrows show the hierarchy. The dotted ones show links to follow while reading.

```mermaid
flowchart LR
  A["Rug cleaning in Chicago"] --> B["Wool rug cleaning"]
  B --> C["Red wine stain on a wool rug"]
  C -. "the stain did not come out" .-> B
  B -. "what to do until the pickup" .-> C
  A -. "most delicate material" .-> B
```

This is the same map in the format of this repository.

```json
{
  "spec_version": "1.0",
  "map": {
    "name": "Northside Rug Care, a fictional rug washing company",
    "fictional": true,
    "source_context": "Rug washing company with its own workshop. It earns money from washing and repair.",
    "central_entity": "rug cleaning",
    "audience": "People who own a wool or handmade rug and are afraid of ruining it",
    "language": "en",
    "market": "Chicago",
    "out_of_scope": [{"topic": "Carpet installation", "reason": "The company has no installers."}]
  },
  "nodes": [
    {
      "id": "rug-cleaning", "title": "Rug cleaning in Chicago",
      "type": "pillar", "section": "core", "parent": null,
      "owner_query": "rug cleaning chicago", "intent": "transactional", "decision": "create",
      "questions": ["How does the pickup work?"],
      "unique_input": "Photos of the workshop and the pickup route",
      "links_to": [{"to": "wool-rug-cleaning", "reason": "Most delicate material the company washes"}]
    },
    {
      "id": "wool-rug-cleaning", "title": "Wool rug cleaning",
      "type": "cluster", "section": "core", "parent": "rug-cleaning",
      "owner_query": "wool rug cleaning chicago", "intent": "commercial", "decision": "create",
      "questions": ["Will the rug shrink?"],
      "unique_input": "Washing steps explained by the person in charge of the workshop",
      "links_to": [{"to": "wine-stain-wool-rug", "reason": "What to do until the pickup"}]
    },
    {
      "id": "wine-stain-wool-rug", "title": "Red wine stain on a wool rug",
      "type": "support", "section": "outer", "parent": "wool-rug-cleaning",
      "owner_query": "red wine stain wool rug", "intent": "informational", "decision": "create",
      "questions": ["What should I do in the first minutes?"],
      "unique_input": "Photos of stains the company treated and of the ones it refused",
      "links_to": [{"to": "wool-rug-cleaning", "reason": "The stain did not come out"}]
    }
  ]
}
```

## What the validator checks

Save the file and run `python -m topicalmap validate map.json`. These rules cover the structure.

| Rule | Level | What it finds |
|---|---|---|
| TM01 | error | Two pages with the same owner query |
| TM02 | error | A parent that does not exist, that is not a page, or that closes a cycle |
| TM05 | error | A link to a node that does not exist or did not become a page |
| TM06 | warning | A page with a parent that no page of the map links to |
| TM07 | warning | An outer page whose links never reach a core page |
| TM09 | warning | Pages under the same parent whose owner queries share most of their words |
| TM11 | warning | A query claimed by two pages, in the owner query or in the network |

TM06 ignores pages without a parent, because it assumes that they are in the navigation of the site. TM09 compares words, not meaning. Its limit was chosen by this project and has no relation to any number from Google, so read both pages before you merge them.

To see several findings at once, validate the [map with mistakes](../../examples/with-mistakes/map.json).

## Common mistakes

- **Linking everything to everything:** the reader no longer knows which step comes next;
- **linking only downward:** the reader of a support page finds no way to the service;
- **hiding orphans in the sitemap:** a page listed there still needs a link from another page;
- **using the menu as the map:** a menu shows a few pages and gives no reasons;
- **forgetting old links after a merge:** update the pages that pointed to the old URL.

## Next step

The structure is ready for readers and search engines. The next chapter adds what the map needs for AI answer systems.
