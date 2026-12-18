# Literature

What is already known around the programme's questions, kept separate from our
own results.

```
literature/
  map.md          the landscape, organised by the parts of the root question
  alerts.md       prior work that pre-empts, contradicts or constrains something we plan
  leads.md        works not yet read or verified
  bibliography.md index of the reference guide: one row per work, with key, use, check and where it appears here
  project-history.md  the guide's project entries (p01 to p18), as the guide describes them
  notes/          one file per important work: <firstauthor><year>-<keyword>.md
  sources/        the reference guide of 17 December 2026: 101 works, each with a use and a check
  requests/
    L001-landscape/
      brief.md    what was asked
      report.md   what was found
    L003-still-results/
      brief.md
      report.md
```

## IDs

Literature requests are `L001`, `L002`, ... A request is either a landscape
pass or a specific question raised by an iteration, a review or a synthesis.

## Rules

1. Every cited work is opened and checked. Nothing is cited from memory. Each
   note records the link, what was read (abstract, full text, or a secondary
   source) and the date.
2. A note separates what the work shows from what we take it to mean for us.
3. Peer-reviewed work, preprints and other sources are labelled as such.
   Disagreement in the literature is reported, not resolved by choosing a side.
4. Literature informs the programme. It does not change it. A work enters the
   programme only through a decision in `log/decisions.md`, made at assessment
   or synthesis. The literature folder never edits `programme/` or `log/`.
5. Anything that pre-empts or contradicts a planned iteration goes in
   `alerts.md` at once, with the iteration or question it bears on.
6. Paraphrase. Quote at most a short phrase from any one source.

## Note format

```yaml
---
key: still2012-prediction
citation: full reference
link: DOI or URL
type: peer-reviewed        # or preprint, thesis, book, review
read: full text            # or abstract, secondary source
checked: 2026-12-17
bears_on: [Q1.3, P05]
---
```

Then four short sections: what it asks, what it shows and how, what it leaves
open, what it means for us.
