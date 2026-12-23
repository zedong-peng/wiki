# Zedong's Wiki

A public site at https://zedongpeng.com/wiki/: Research, then an area, then its works, a few of which have a page. English at the root, Chinese at the same path under `zh/`. Nothing private goes in: no chat messages, internal documents or unpublished ideas.

## Where things are

- `_data/areas.yml`: the areas on the home page, in order.
- `_data/topics/<area>.yml`: the area's sections and works, with authors, links and BibTeX. Both languages read it, so a fact about a work is written once. `year` is when the work first appeared and `venue` where it was published, with its own year when known. `aka` is the name people use when the title does not say it. More than 20 authors are the first and `others`; a work with a page lists them all.
- `<area>/index.md` and `zh/<area>/index.md`: an area's introduction.
- `<area>/<page>.md` and `zh/<area>/<page>.md`: a work's page in each language. `ref` is the work's `id` in the data file, whose `page` names the file.
- The style, header and footer come from the homepage (`/assets/` on zedongpeng.com). `assets/wiki.css` holds only what the wiki adds.

## Areas

- One level. Do not put groups above the areas or split an area into pages; an area page has sections.
- An area is about as broad as a research team at Anthropic or OpenAI: pretraining, post-training, alignment, robotics. There are seven. It is named for the whole field, not for the works it holds today, so later works have a place.
- A new topic starts in an existing section, then as a section of its own. Add an area only when a work fits none of them.

## Adding a work

1. Add it only if it is worth keeping: much used by others (about 90 citations is a fair sign), or evidence that changes the picture. Most works need only their entry in the data file; write a page for one Zedong has read or keeps coming back to.
2. Check the title, first author and link against the original.
3. For a page, read the original, not a summary of it. Every number comes from there.
4. Write for someone who has not read it: what problem, how it works, what was found, where it falls short.
5. Link the paper, code or post. Do not store PDFs or code. For a blog post, add a Wayback Machine link as `archive`.
6. Write both languages. When one changes, change the other.
7. `reviewed: <date>` in the page's front matter says Zedong checked it against the original. Only Zedong adds it. Zedong's opinions go under a `## My view` heading, in Zedong's words.

Check with `python3 preview.py`, which builds the site and writes a copy to open from disk.
