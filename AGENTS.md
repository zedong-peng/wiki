# Zedong's Wiki

A public site at https://zedongpeng.com/wiki/: Research, then an area, then its works, a few of which have a page. English at the root, Chinese at the same path under `zh/`. Nothing private goes in: no chat messages, internal documents or unpublished ideas.

## Where things are

- `_data/areas.yml`: the areas on the home page.
- `_data/topics/<area>.yml`: the area's sections and works, with authors, links and BibTeX. Both languages read it, so a fact about a work is written once.
- `<area>/<page>.md` and `zh/<area>/<page>.md`: a work's page in each language. `ref` is the work's `id` in the data file, whose `page` names the file.
- The style, header and footer come from the homepage (`/assets/` on zedongpeng.com). `assets/wiki.css` holds only what the wiki adds.

## Adding a work

1. Add it only if it is worth keeping: much used by others, or evidence that changes the picture. A work that only needs a link gets no page.
2. Read the original, not a summary of it. Every number on the page comes from there.
3. Write for someone who has not read it: what problem, how it works, what was found, where it falls short.
4. Link the paper, code or post. Do not store PDFs or code. For a blog post, add a Wayback Machine link as `archive`.
5. Write both languages. When one changes, change the other.
6. `reviewed: <date>` in the page's front matter says Zedong checked it against the original. Only Zedong adds it. Zedong's opinions go under a `## My view` heading, in Zedong's words.

Check with `python3 preview.py`, which builds the site and writes a copy to open from disk.
