#!/usr/bin/env python3
"""Build the wiki and write a copy that opens from disk: python3 preview.py, then open _preview/index.html.

Needs Docker and a checkout of the homepage beside this one, whose stylesheet, header and footer the wiki uses.
"""
import pathlib, re, shutil, subprocess, os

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
for name in ("site-header", "site-footer", "copy"):
    text = (home / f"_site/assets/js/{name}.js").read_text()
    (out / f"home/{name}.js").write_text(re.sub(r'href=(\\?["\'])/', r"href=\1https://zedongpeng.com/", text))
for page in out.rglob("*.html"):
    up = "../" * len(page.relative_to(out).parts[:-1])
    text = page.read_text()
    text = re.sub(r'(href|src)="/assets/(?:css|js)/', rf'\1="{up}home/', text)
    text = re.sub(r'href="/wiki/([^"#]*)', lambda m: f'href="{up}{m[1]}' + ("index.html" if not m[1] or m[1].endswith("/") else ""), text)
    text = re.sub(r'href="((?:\.\./)*(?:[\w-]+/)+)"', r'href="\1index.html"', text)
    page.write_text(text)
# Every work should be mentioned in an article, in both languages. Notes pages (w-box) don't count.
pages = {p.relative_to(out).as_posix(): p.read_text().split("<details")[0] for p in out.rglob("*.html")}
articles = {lang: "".join(t for p, t in pages.items() if p.startswith("zh/") == bool(lang) and "w-box" not in t) for lang in ("", "zh/")}
for data in sorted((here / "_data/topics").glob("*.yml")):
    for lang, article in articles.items():
        for url in re.findall(r'^  url: "(.*)"$', data.read_text(), re.M):
            if f'href="{url}"' not in article:
                print(f"not mentioned in {lang}{data.stem}: {url}")
# Every page should be listed on the home page, and every link between pages should lead to one.
for lang in ("", "zh/"):
    home = out / lang / "index.html"
    listed = {(home.parent / h).resolve() for h in re.findall(r'href="([^"#:]+)"', home.read_text())}
    for page in out.rglob("*.html"):
        if page.relative_to(out).as_posix().startswith("zh/") == bool(lang) and page != home and page.resolve() not in listed:
            print(f"not on the {lang}home page: {page.relative_to(out)}")
for page in out.rglob("*.html"):
    for href in re.findall(r'href="([^"#:]+\.html)"', page.read_text()):
        if not (page.parent / href).resolve().is_file():
            print(f"broken link in {page.relative_to(out)}: {href}")
print(out / "index.html")
