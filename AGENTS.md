# Zedong's Wiki

The works are in `_data/topics/`. To add or change one, follow [llmwiki-collect](https://github.com/zedong-peng/zedong-skill/blob/main/llmwiki-collect/SKILL.md).

Every subject has its own short page (`layout: concept`, `areas: [...]`), such as `agents/memory.md`. A subject shared by several areas has one page at the top, such as `formal-verification/`. Put a work's sentence on its subject's page, not in the area's article (`<area>/index.md`), which holds only a short introduction. Wherever a page mentions another page's subject, link to that page. `pages` in `_data/areas.yml` lists each area's subject pages in order, and the home page and the area's page are built from that list. A notes page names its subject's page with `parent:`. `python3 preview.py` warns about any page missing from the home page and any link that leads nowhere.

The Websites page lists `_data/websites.yml`, both languages in one file.

The Timeline page lists `_data/timeline.yml` (newest first), both languages in one file.
