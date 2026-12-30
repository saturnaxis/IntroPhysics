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

def identify(root, sha):
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("Expected full source SHA")
    for p in root.rglob("*.html"):
        s = p.read_text(encoding="utf-8")
        if "</head>" not in s or "</body>" not in s:
            raise ValueError(f"Missing HTML entry points: {p}")
        s = s.replace("</head>", '<meta name="robots" content="noindex,nofollow">\n</head>', 1)
        s = s.replace("</body>", f'<aside style="padding:0.5rem;text-align:center">Development preview · v1.4.00.02 · {sha[:12]}</aside>\n</body>', 1)
        p.write_text(s, encoding="utf-8")
    (root / "preview-source.json").write_text(json.dumps({"sha": sha, "development": "1.4.00.02"}) + "\n")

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
    a = sub.add_parser("assemble")
    for name in ("production", "preview", "output"):
        a.add_argument(name, type=Path)
    args = p.parse_args()
    if args.cmd == "configure":
        configure()
    elif args.cmd == "identify":
        identify(args.root, args.sha)
    else:
        assemble(args.production, args.preview, args.output)
