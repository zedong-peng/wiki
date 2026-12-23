# Zedong's Wiki

A public site at https://zedongpeng.com/wiki/: Research, then an area, then its works, a few of which have a page. English at the root, Chinese at the same path under `zh/`. Nothing private goes in: no chat messages, internal documents or unpublished ideas.

## Where things are

- `_data/areas.yml`: the areas on the home page, in order.
- `_data/topics/<area>.yml`: the area's sections and works, with authors, links and BibTeX. Both languages read it, so a fact about a work is written once. `year` is when the work first appeared and `venue` where it was published, with its own year when known. `aka` is the name people use when the title does not say it. More than 20 authors are the first and `others`; a work with a page lists them all.
- `<area>/index.md` and `zh/<area>/index.md`: an area's introduction.
- `<area>/<page>.md` and `zh/<area>/<page>.md`: a work's page in each language. `ref` is the work's `id` in the data file, whose `page` names the file.
- The style, header and footer come from the homepage (`/assets/` on zedongpeng.com). `assets/wiki.css` holds only what the wiki adds.

## Areas

One level: no groups above the areas, no pages below them except a work's own. The five areas are the steps of making and using a model. A work goes to the first one that fits, so it has exactly one place:

1. Its main result is a test, or it looks inside a model to explain it: Understanding and evaluation.
2. It sees, predicts or acts in the physical world: Multimodal and robotics. An agent whose actions end in a robot goes here.
3. It gets things done in software without changing the weights: Agents.
4. It makes a trained model run faster or cheaper, or is about hardware: Systems and hardware.
5. It is about how a model is built or how its weights learn: Models and training.

Alignment is a purpose, not a step, so it is not an area: training a model to behave well is in Models and training, as in Anthropic's own account of how Claude is trained. Sections follow the frontier labs where they have a division to follow: the training sections are modelled on Anthropic's stages.

The areas are settled (2026-12-23). A new topic goes into an existing section. Do not regroup unless Zedong asks.

## Adding a work

1. The wiki stays small enough to read: under 100 works, and at most about eight in a section. Add a work only if Zedong brought it up or already knows it, and it is one its field cannot be understood without, or it changes the picture. Many citations or a place on somebody's list are not enough. When a section is full, a new work replaces the weakest one. Most works need only their entry in the data file; write a page for one Zedong has read or keeps coming back to.
2. Check the title, first author and link against the original.
3. For a page, read the original, not a summary of it. Every number comes from there.
4. Write for someone who has not read it: what problem, how it works, what was found, where it falls short.
5. Link the paper, code or post. Do not store PDFs or code. For a blog post, add a Wayback Machine link as `archive`.
6. Write both languages. When one changes, change the other.
7. `reviewed: <date>` in the page's front matter says Zedong checked it against the original. Only Zedong adds it. Zedong's opinions go under a `## My view` heading, in Zedong's words.

Check with `python3 preview.py`, which builds the site and writes a copy to open from disk.
