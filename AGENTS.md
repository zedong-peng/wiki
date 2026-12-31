# Zedong's Wiki

Zedong's Wiki is written like a small encyclopedia, not a nested directory. The repo is public: keep prose plain and restrained, verify every factual claim against a primary source, and put no unpublished ideas here.

- **Home (`index.md`, `zh/index.md`)**: short plain-prose introduction explaining that this is Zedong's wiki (his personal context) and linking only the top-level areas, Websites and Timeline. Do not list subpages on the home page.
- **Area articles (`<area>/index.md`, `zh/<area>/index.md`)**: write directly about the area in prose, using headings when helpful, and link inline to primary sources (`[name][id]` from `_data/topics/<area>.yml`) or to standalone wiki pages. Do not turn an area page into a directory of links.
- **Standalone subject pages (`layout: concept`, `areas: [...]`) and notes pages (`layout: work`)**: split a topic into its own page only when it is shared across areas (such as `formal-verification/`), substantial on its own, or carries dedicated notes pages (`parent:` when under a subject page, omitted when directly under an area). Short 1–2 paragraph subjects stay inside their area article.
- **Cross-links**: wherever a page mentions another page's or section's subject, link to it (use explicit `{#anchor}` IDs on headings that other pages link to, so EN and ZH share the same anchor).
- **Works**: store primary sources in `_data/topics/<area>.yml` (shared by both languages) following the [`wiki`](https://github.com/zedong-peng/zedong-skill/blob/main/wiki/SKILL.md) skill. Every work should be cited in an article in both languages.
- **Websites & Timeline**: `_data/websites.yml` and `_data/timeline.yml` (newest first, short untitled entries by Zedong—agents do not post to Timeline, since ongoing runs live on experiment pages), both languages in one file; Timeline exposes `timeline/feed.xml` and shares giscus comments under `wiki/timeline/`.
- **Check**: run `python3 preview.py` to verify that every work is cited in both languages, every page is reachable from its language's home page, and no internal links are broken.
