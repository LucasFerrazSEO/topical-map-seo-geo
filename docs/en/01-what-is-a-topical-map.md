[Contents](README.md) · [Next](02-before-the-map.md)

# What is a topical map?

A topical map is a plan of the topics, entities and pages a website needs, with one owner page per search intent and the links between them. Before anyone writes, it says which pages should exist, what each one is responsible for and how a reader moves from one to the next.

Take a dental clinic that wants to appear when people in its city look for a dentist. A list of keywords would show "dental implants", "dental implant cost" and "dentist open on Saturday". The map says that implants get a page, that the cost is a section of that page and that the Saturday page joins the emergency page. It also says why. The [full example](../../examples/dental-clinic/README.md) has 13 topics, and 10 of them are pages.

## Two other things with a similar name

- **Topographic map:** a map of terrain, with elevation and contour lines;
- **Topic Maps (ISO/IEC 13250):** a [standard for representing knowledge](http://www.isotopicmaps.org/sam/sam-model/), with its own vocabulary and no relation to planning a website.

This repository covers neither. When you search for the subject, add "SEO" to the query. In the results read for the [map of this subject](../../examples/topical-map-topic/map.json) on 2026-12-22, the query without that word returned viewers of topographic maps.

## How it differs from similar plans

These terms are easy to confuse, and each one answers a different question.

| Term | What it is | Question it answers | What it leaves open |
|---|---|---|---|
| Topical map | Plan of topics, entities, pages and links for a whole site | Which pages should exist, and why? | The text of each page |
| Topic cluster | A main page and the supporting pages linked to it | What supports this main page? | The rest of the site |
| Content silo | A group of pages that link mostly among themselves, often following the folders | Which pages stay together? | Useful links to other groups |
| Keyword map | A table that assigns queries to URLs | What does each URL target? | Why the page exists and how it connects |
| Site architecture | Menus, folders, URLs and navigation | How does a visitor or a crawler get around? | Whether each topic deserves a page |

They work together. A topical map can hold several clusters, it contains the information of a keyword map, and it feeds the site architecture. If you already have a keyword map, you have a good part of the raw material. The decisions and the reasons are what is missing.

## The parts of a map

A map in this repository is a single file with a header and a list of nodes.

**The header** describes the business: source context, central entity, audience, language, market and the topics that stay out. [Chapter 2](02-before-the-map.md) covers each field.

**Each node** is a topic with a decision. These are the fields that matter most:

| Field | What it says | Example |
|---|---|---|
| `owner_query` | The one query this page owns on the site | dental implants austin |
| `query_network` | Other queries the same page answers | single tooth implant |
| `intent` | What the person wants to do | commercial |
| `decision` | create, keep, improve, merge, section or skip | create |
| `reason` | Why the decision was taken | Treatment with its own price and dentist in charge |
| `unique_input` | What the page has that the current results do not | The price range charged by the clinic |
| `links_to` | Where the reader goes next, with a reason | Insurance and payment |

Topics that did not become pages stay in the file. A map that shows only the approved pages loses the reasoning, and the same discussion starts again a few months later.

## What a map does not do

A map organizes decisions. It does not write the pages, and it gives no assurance of ranking, traffic or citation in AI answers.

It also does not produce a score of topical authority. Google describes a system called topic authority, used for newsy queries in specialized areas ([EV-06](../../data/EVIDENCE.md#ev-06)). That description is about news publications and does not present a general score for any site.

There is an official text closer to the purpose of a map. Among its questions for self-assessment, Google asks whether the site has a primary purpose or focus, and whether it produces lots of content on many topics hoping that some of it performs well ([EV-04](../../data/EVIDENCE.md#ev-04)). They are questions to think about, not a metric. A map gives you a place to write the answers. [Chapter 9](09-what-the-evidence-supports.md) goes through the studies and their limits.

## When is a topical map not worth it?

A topical map is not worth the work when there is no decision to take or nobody to act on it. These are common cases.

- **The site has one offer and a handful of pages:** a list with the owner query of each page is enough;
- **the offer is still changing:** if the company does not know what it will sell next quarter, the map will be wrong before it is finished;
- **the problem is elsewhere:** a broken contact form or pages blocked from crawling will not improve with more planning;
- **nobody will write or update the pages:** start with the two or three pages the team can keep in good shape;
- **the page is temporary:** an event or a campaign needs a page and a date to remove it.

The map starts to pay for itself when several people create pages, when the site has old pages that overlap, or when someone asks for "one page for each variation" and you need a reasoned answer.

## Common mistakes

- **Calling a list of keywords a map:** without decisions and links, it is research material;
- **measuring the map by its size:** a long map with no refusal has probably not been reviewed;
- **drawing before deciding:** a tidy diagram can hide two pages that answer the same question;
- **treating the map as finished:** new services, new questions and new results change the decisions.

## Next step

Before listing any topic, write down who the site belongs to and whom it serves. The next chapter covers the five answers that decide what may enter the map.
