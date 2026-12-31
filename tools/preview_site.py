"""Preview-only configuration and deterministic site assembly."""
import argparse
import hashlib
import json
import shutil
from pathlib import Path
import re

def configure():
    import yaml
    p = Path("_config.yml")
    cfg = yaml.safe_load(p.read_text())
    cfg["repository"]["branch"] = "development"
    cfg["html"]["baseurl"] = "https://saturnaxis.github.io/IntroPhysics/preview/"
    cfg["html"].pop("analytics", None)
    p.write_text(yaml.safe_dump(cfg, sort_keys=False))

def identify(root, sha, development="1.4.00.02"):
    if not re.fullmatch(r"\d+(?:\.\d+)+", development):
        raise ValueError("Invalid development version")
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("Expected full source SHA")
    for p in root.rglob("*.html"):
        s = p.read_text(encoding="utf-8")
        if p.relative_to(root).as_posix() == "Chapter05/newtons-laws.html":
            s = s.replace('href="https://colab.research.google.com/github/saturnaxis/IntroPhysics/blob/main/docs/draw_fbd_starter.ipynb"', 'href="https://colab.research.google.com/github/saturnaxis/IntroPhysics/blob/development/docs/draw_fbd_starter.ipynb"')
        meta = '<meta name="robots" content="noindex,nofollow">'
        # Redirects and embedded fragments may omit closing tags.
        # Do not wrap fragments or alter their relative URL semantics.
        if re.search(r"</head\s*>", s, re.I):
            s = re.sub(r"</head\s*>", lambda m: meta + "\n" + m.group(), s, count=1, flags=re.I)
        elif re.search(r"<head(?:\s[^>]*)?>", s, re.I):
            s = re.sub(r"<head(?:\s[^>]*)?>", lambda m: m.group() + "\n" + meta, s, count=1, flags=re.I)
        else:
            start = re.match(r"\s*<!doctype[^>]*>\s*(?:<html[^>]*>\s*)?", s, re.I)
            pos = start.end() if start else 0
            s = s[:pos] + meta + "\n" + s[pos:]
        if re.search(r"</body\s*>", s, re.I) and not re.search(r'<meta\b[^>]*http-equiv\s*=\s*["\']?refresh', s, re.I):
            banner = f'<aside style="padding:0.5rem;text-align:center">Development preview · v{development} · {sha[:12]}</aside>'
            header = f'<aside id="development-preview-header" aria-label="Development preview provenance" style="position:sticky;top:0;z-index:1100;background:var(--pst-color-background,#fff);color:var(--pst-color-text-base,#222);border-bottom:1px solid currentColor;padding:0.25rem 0.75rem;text-align:center;font-size:0.85rem;overflow-wrap:anywhere">Development preview · v{development} · <a href="https://github.com/saturnaxis/IntroPhysics/commit/{sha}">{sha[:12]}</a></aside>'
            s = re.sub(r"(<body(?:\s[^>]*)?>)", lambda m: m.group() + "\n" + header, s, count=1, flags=re.I)
            s = re.sub(r"</body\s*>", lambda m: banner + "\n" + m.group(), s, count=1, flags=re.I)
        p.write_text(s, encoding="utf-8")
    (root / "preview-source.json").write_text(json.dumps({"sha": sha, "development": development}) + "\n")

def fingerprint(root):
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob("*") if p.is_file() and p.relative_to(root).parts[0] != "preview"}

def assemble(production, preview, output):
    for p in (production, preview):
        if not (p / "home.html").is_file() or not (p / "index.html").is_file():
            raise ValueError("Incomplete site")
    if not (preview / "preview-source.json").is_file():
        raise ValueError("Missing preview provenance")
    if output.exists() or any(output.resolve().is_relative_to(p.resolve()) or p.resolve().is_relative_to(output.resolve()) for p in (production, preview)):
        raise ValueError("Output must be a new independent directory")
    expected = fingerprint(production)
    shutil.copytree(production, output, ignore=lambda path, names: ["preview"] if Path(path) == production and "preview" in names else [])
    shutil.copytree(preview, output / "preview")
    if fingerprint(output) != expected:
        raise ValueError("Production changed")
    return expected

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("configure")
    i = sub.add_parser("identify")
    i.add_argument("root", type=Path)
    i.add_argument("sha")
    i.add_argument("--review", type=Path)
    a = sub.add_parser("assemble")
    for name in ("production", "preview", "output"):
        a.add_argument(name, type=Path)
    args = p.parse_args()
    if args.cmd == "configure":
        configure()
    elif args.cmd == "identify":
        if args.review is not None:
            from review_markers import apply
            apply(args.root, args.review)
        development = json.loads(args.review.read_text())["revision"] if args.review is not None else "1.4.00.02"
        identify(args.root, args.sha, development)
    else:
        assemble(args.production, args.preview, args.output)
