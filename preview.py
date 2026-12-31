#!/usr/bin/env python3
"""Build the wiki and write a copy that opens from disk: python3 preview.py, then open _preview/index.html.

Needs Docker and a checkout of the homepage beside this one, whose stylesheet, header and footer the wiki uses.
"""
import collections, pathlib, re, shutil, subprocess, os

here = pathlib.Path(__file__).resolve().parent
home = here.parent / "zedong-peng.github.io"
out = here / "_preview"
image = os.environ.get("JEKYLL_IMAGE", "zp-jekyll:latest")

shutil.rmtree(out, ignore_errors=True)
out.mkdir()
subprocess.run(["docker", "run", "--rm", "--user", f"{os.getuid()}:{os.getgid()}", "-e", "HOME=/tmp", "-e", "JEKYLL_NO_BUNDLER_REQUIRE=true", "-v", f"{here}:/w", "-w", "/w",
                "--entrypoint", "jekyll", image, "build", "--quiet", "--disable-disk-cache", "-d", "/w/_preview"], check=True)
(out / "home").mkdir()
shutil.copy(home / "assets/css/site.css", out / "home/site.css")
for name in ("site-header", "site-footer", "copy", "giscus-setup"):
    src = home / f"_site/assets/js/{name}.js"
    if src.is_file():
        text = src.read_text()
        (out / f"home/{name}.js").write_text(re.sub(r'href=(\\?["\'])/', r"href=\1https://zedongpeng.com/", text))
for page in out.rglob("*.html"):
    up = "../" * len(page.relative_to(out).parts[:-1])
    text = page.read_text()
    text = re.sub(r'(href|src)="/assets/(?:css|js)/', rf'\1="{up}home/', text)
    text = re.sub(
        r'(href|src)="/wiki/([^"#]*)(#[^"]*)?"',
        lambda m: f'{m[1]}="{up}{m[2]}' + ("index.html" if m[1] == "href" and (not m[2] or m[2].endswith("/")) else "") + (m[3] or "") + '"',
        text,
    )
    text = re.sub(r'href="((?:\.\./)+(?:\w[\w-]*/)*|(?:\w[\w-]*/)+)(#[^"]*)?"', r'href="\1index.html\2"', text)
    page.write_text(text)
# Every work should be mentioned in an article, in both languages. Notes pages (w-box) don't count.
pages = {p.relative_to(out).as_posix(): p.read_text().split("<details")[0] for p in out.rglob("*.html")}
articles = {lang: "".join(t for p, t in pages.items() if p.startswith("zh/") == bool(lang) and "w-box" not in t) for lang in ("", "zh/")}
for data in sorted((here / "_data/topics").glob("*.yml")):
    for lang, article in articles.items():
        for url in re.findall(r'^  url: "(.*)"$', data.read_text(), re.M):
            if f'href="{url}"' not in article:
                print(f"not mentioned in {lang}{data.stem}: {url}")
# Every internal link and anchor should resolve, and every page should be reachable from its language's home page.
for page in sorted(out.rglob("*.html")):
    text = page.read_text()
    for href, anchor in re.findall(r'href="([^"#:]*)(#[^"]*)?"', text):
        if href.startswith("http") or (not href and not anchor):
            continue
        if href and not href.endswith(".html"):
            continue
        target = (page.parent / href).resolve() if href else page.resolve()
        if not target.is_file():
            print(f"broken link in {page.relative_to(out)}: {href}{anchor or ''}")
        elif anchor and f'id="{anchor[1:]}"' not in target.read_text():
            print(f"broken anchor in {page.relative_to(out)}: {href}{anchor}")
for lang in ("", "zh/"):
    start = (out / lang / "index.html").resolve()
    seen = {start}
    queue = collections.deque([start])
    while queue:
        cur = queue.popleft()
        for href in re.findall(r'href="([^"#:]+\.html)(?:#[^"]*)?"', cur.read_text()):
            nxt = (cur.parent / href).resolve()
            if nxt.is_file() and nxt not in seen and nxt.relative_to(out.resolve()).as_posix().startswith("zh/") == bool(lang):
                seen.add(nxt)
                queue.append(nxt)
    for page in sorted(out.rglob("*.html")):
        if page.relative_to(out).as_posix().startswith("zh/") == bool(lang) and page.resolve() not in seen:
            print(f"unreachable from {lang}home: {page.relative_to(out)}")
print(out / "index.html")
