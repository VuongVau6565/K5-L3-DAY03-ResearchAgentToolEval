---
name: cite
track: bonus
kind: local_formatter
requires_env: []
inputs: [title, authors, year, url, style]
outputs: [style, citation]
side_effect: false
---
# cite

Generates an APA or BibTeX citation from the title, authors, year, and URL.
Only `title` is required. A missing year becomes "n.d." in APA; other missing fields are left out.
Returns an error dict if the title is empty, the year is not a number, or the style is not supported.
It does not fetch data or guess missing information.