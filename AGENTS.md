# Zedong's Wiki

A public site at https://zedongpeng.com/wiki/: one list of works on AI research, with a tab for each area. English at the root, Chinese at the same path under `zh/`. Nothing private goes in: no chat messages, internal documents or unpublished ideas.

## Files

- `_data/areas.yml`: the areas, in the order of the tabs.
- `_data/topics/<area>.yml`: the works of an area. Both languages read it, so a work is written once. `year` is when it first appeared, `venue` where it was published, `aka` the name people use when the title does not say it. More than 20 authors are the first and `others`.
- `<area>/<name>.md` and `zh/<area>/<name>.md`: notes on a work, for the few that have them. `ref` is the work's `id`; the work's `page` is `<area>/<name>`.
- `_layouts/list.html` draws the list and the tabs, `_layouts/work.html` the notes. The rest of the style comes from the homepage.

## Areas

A work goes to the first area that fits, so it has one place:

1. Evaluation: its main result is a test, or it looks inside a model to explain it.
2. Robotics: it predicts or acts in the physical world, world models and agents that drive a robot included.
3. Agents: it gets things done in software without changing the weights.
4. Systems: it makes a trained model faster or cheaper, or is about hardware.
5. Training: how a model is built and how its weights learn, alignment included.

Names are one word. No groups, sections, introductions or descriptions: every division and every sentence costs upkeep. Do not regroup unless Zedong asks.

## Adding a work

1. Add it if Zedong brought it up or knows it, and it matters to its field. Citations or a place on somebody's list are not enough. Keep the wiki under 100 works.
2. Check the title, first author, year and link against the original. Link it; do not store PDFs or code. A blog post also gets a Wayback Machine link as `archive`.
3. Write notes only when Zedong asks. Read the original, take every number from it, and write both languages: what problem, how it works, what was found, where it falls short.
4. `reviewed: <date>` says Zedong checked the notes. Only Zedong adds it, and Zedong's opinions go under `## My view` in Zedong's words.

`python3 preview.py` builds the site and writes a copy to open from disk.
