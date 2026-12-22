[Contents](README.md) · [Previous](01-what-is-a-topical-map.md) · [Next](03-research.md)

# Before the map

Before you list any topic, write down the source context, the central entity, the audience, the market and what stays out of scope. These five answers fill the header of the map, and every later decision depends on them.

Without these answers, any topic looks reasonable. With them, most doubtful topics get an answer in one line.

The examples in this chapter use a fictional company, Northside Rug Care, which washes rugs in Chicago. Some of the terms are working concepts created by practitioners. The column `origin` of the [glossary](../../data/glossary.csv) credits each one.

## Source context

Source context says who publishes the site, what it offers and how it earns money. It is a working concept, not a Google metric ([EV-16](../../data/EVIDENCE.md#ev-16)).

| | Example |
|---|---|
| Bad | We are a company passionate about rugs and committed to quality |
| Good | Rug washing company with its own workshop. It earns money from washing and repair, with pickup at home. It does not sell rugs |

The bad version fits any company, so it excludes nothing. The good version already takes a decision, because a page comparing rug brands does not help a company that sells no rugs.

To test yours, remove the company name. If the sentence could describe a competitor with another business model, add how the money comes in.

## Central entity

The central entity is the one thing the whole site is about. Every page should have a relation to it that you can say aloud.

| | Example |
|---|---|
| Bad | Home, decoration and well-being |
| Good | Rug cleaning |

"Home, decoration and well-being" is three subjects, and each one could fill a site. With "rug cleaning", a page about moths in wool rugs has a clear relation. A page about choosing curtains has none.

A local business can use itself as the central entity, as the [dental clinic](../../examples/dental-clinic/README.md) does. A site that explains a subject uses the subject. Choose one and keep it.

## Audience

The audience says who searches and what they need to decide. Age and income rarely help here. The decision does.

| | Example |
|---|---|
| Bad | Women and men from 25 to 60 who care about their homes |
| Good | People who own a wool or handmade rug, are afraid of ruining it and need to decide between cleaning at home and sending it out |

The good version suggests topics on its own, such as what is safe to do at home, when to stop and what happens in the workshop.

If two audiences make different decisions, name both. A company that serves hotels and families has two sets of questions, even when the service is the same.

## Market

The market is the country, region or city served. It decides the language, the place where you read the search results and which local pages make sense.

| | Example |
|---|---|
| Bad | Everywhere |
| Good | Chicago and the suburbs covered by the pickup route |

Write the place where the company can deliver, even if it hopes to grow. An informational page can attract readers from other countries, but the header records whom the business can serve today.

## Out of scope

The field `out_of_scope` lists the topics you decided not to cover, each with a reason. The validator warns when it is empty (rule TM10).

| | Example |
|---|---|
| Bad | Irrelevant topics |
| Good | Carpet installation: the company has no installers and refuses these calls |

Write the topics that someone will suggest, the ones that are close enough to be tempting. "Quantum physics" does not need an entry. "How to choose a rug" does.

A topic can leave the list later. If the company starts selling rugs, the source context changes first, and the entry is reviewed after that.

## The header in the file

```json
{
  "name": "Northside Rug Care, a fictional rug washing company",
  "fictional": true,
  "source_context": "Rug washing company with its own workshop. It earns money from washing and repair, with pickup at home. It does not sell rugs.",
  "central_entity": "rug cleaning",
  "audience": "People who own a wool or handmade rug and need to decide between cleaning at home and sending it out",
  "language": "en",
  "market": "Chicago and the suburbs covered by the pickup route",
  "out_of_scope": [
    {"topic": "Carpet installation", "reason": "The company has no installers and refuses these calls."},
    {"topic": "How to choose a rug", "reason": "The company does not sell rugs, so the reader has no next step here."}
  ]
}
```

## The same question on two sites

Take the question "how to remove a red wine stain from a wool rug". It makes sense for both sites below, and the map treats it differently.

| | Rug washing company | Online rug shop |
|---|---|---|
| How it earns money | Washing and repair | Selling new rugs |
| What the reader needs next | To know if the stain still comes out, and who can do it | To know which material is easier to keep |
| Decision | `create`: its own page in the outer section | `section` of the care guide that goes with the products |
| What the company can add | Photos of stains it treated and the cases it refused | Care instructions for the materials it sells |
| Where the page leads | To the page about washing wool rugs | To the rugs suggested for dining rooms |

The query is the same on both sides, and so is its search volume. The source context changes the decision, the content and the link. This is why copying the map of another site gives poor results, even when both sites share a subject.

## Common mistakes

- **Copying the slogan:** institutional sentences do not exclude any topic;
- **describing the company you want to be:** the map would ask for pages with nothing real behind them;
- **filling the header alone:** ask who sells and who answers the phone, because they know which requests are refused;
- **changing the header to fit a topic:** if a popular topic does not fit, it goes to `out_of_scope`, and the header stays.

## Next step

With the header ready, collect topics. The next chapter lists the sources in order of confidence and shows how to record a number so that others can check it.
