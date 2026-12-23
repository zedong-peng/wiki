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
for name in ("site-header", "site-footer", "toc", "copy"):
    text = (home / f"_site/assets/js/{name}.js").read_text()
    (out / f"home/{name}.js").write_text(re.sub(r'href=(\\?["\'])/', r"href=\1https://zedongpeng.com/", text))
for page in out.rglob("*.html"):
    up = "../" * len(page.relative_to(out).parts[:-1])
    text = page.read_text()
    text = re.sub(r'(href|src)="/assets/(?:css|js)/', rf'\1="{up}home/', text)
    text = re.sub(r'href="/wiki/([^"#]*)', lambda m: f'href="{up}{m[1]}' + ("index.html" if not m[1] or m[1].endswith("/") else ""), text)
    text = re.sub(r'href="((?:\.\./)?[\w-]+/)"', r'href="\1index.html"', text)
    page.write_text(text)
print(out / "index.html")
