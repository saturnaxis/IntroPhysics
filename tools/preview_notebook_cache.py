"""Development preview only. Restore native records under audited shared inputs."""
import ast
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from jupyter_cache import get_cache
from notebook_cache_key import execution_payload, isolation_identity

BASE = "d18b8b2946f916a78d46b37b85f9df956dc10e69"
BOOK = frozenset("""
Chapter01/units-and-measurement.ipynb
Chapter02/vectors.ipynb
Chapter03/motion-along-1D.ipynb
Chapter04/motion-in-2D-3D.ipynb
Chapter05/newtons-laws.ipynb
Chapter06/application-of-newtons-laws.ipynb
Chapter07/work-kinetic-energy.ipynb
Chapter08/potential-energy-conservation.ipynb
Chapter09/momentum-collisions.ipynb
Chapter10/fixed-axis-rotation.ipynb
Chapter11/angular-momentum.ipynb
Chapter12/static-equilibrium-elasticity.ipynb
Chapter13/gravitation.ipynb
Chapter14/fluids.ipynb
Movie_review/apollo13.ipynb
Movie_review/ford_ferrari.ipynb
Movie_review/italian_job.ipynb
Movie_review/martian.ipynb
Movie_review/october_sky.ipynb
Movie_review/right_stuff.ipynb
Movie_review/speed.ipynb
Preamble/cite-reuse.ipynb
Preamble/figures-primer.ipynb
Preamble/physics-recruitment.ipynb
Preamble/preparing-homework.ipynb
Preamble/who-for.ipynb
""".split())
GENERATORS = {
    "Chapter05/newtons-laws.ipynb": ["Chapter05/inclined_FBD.png"],
    "Chapter10/fixed-axis-rotation.ipynb": ["_static/plotly/omega_3d.html", "Chapter10/iframe_figures/*.html"],
}
EARTH = "Chapter13/Earth_Western_Hemisphere.jpg"
HOMEWORK = "Preamble/preparing-homework.ipynb"
CONTROLS = ["Chapter01/units-and-measurement.ipynb", "Chapter07/work-kinetic-energy.ipynb"]
CACHE = Path("_build/.jupyter_cache")
REPORT = Path("notebook-dependencies.json")
MANIFEST = "preview-records.json"


# Names that can read or write files, run programs or hide such a call.
IO_NAMES = frozenset("""
open system popen run exec eval compile call check_call check_output Popen getattr globals vars
get post urlopen urlretrieve request chdir mkdir makedirs touch unlink remove rename
rmtree copy2 copyfile copytree move symlink exists is_file glob rglob iterdir listdir walk
genfromtxt fromfile tofile dump environ putenv
""".split())
IO_PREFIXES = ("read_", "write", "load", "save", "imread", "imsave", "to_", "print_", "__import__", "import_module")
FILE_NAME = re.compile(r"\.[A-Za-z][A-Za-z0-9]{1,5}$")


def is_io(name):
    return name in IO_NAMES or name.startswith(IO_PREFIXES)


def footprint(payload):
    """Everything in a notebook that could affect, or depend on, another file.

    Notebooks run in separate kernels, so they can only interact through files.
    A notebook whose footprint is unchanged is isolated: its own record is
    evicted by its content hash and every other record stays valid.
    """
    found = set()
    for cell in payload["cells"]:
        source = "".join(cell["source"])
        try:
            tree = ast.parse(source)
        except SyntaxError:
            found.add("opaque " + source)  # Magics and unfamiliar syntax stay byte-specific.
            continue
        for node in ast.walk(tree):
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                found.add(ast.unparse(node))
            elif isinstance(node, ast.Call):
                target = node.func
                name = target.attr if isinstance(target, ast.Attribute) else getattr(target, "id", "")
                if is_io(name):
                    found.add(ast.unparse(node))
            elif isinstance(node, (ast.Name, ast.Attribute)):
                name = node.id if isinstance(node, ast.Name) else node.attr
                if is_io(name):
                    found.add("name " + name)
            elif isinstance(node, ast.Constant) and isinstance(node.value, str) and FILE_NAME.search(node.value.strip()):
                found.add("file " + node.value)
    return sorted(found)


def inspect_notebook(nb):
    calls, imports, opaque = set(), set(), []
    for index, cell in enumerate(nb["cells"]):
        if cell["cell_type"] != "code":
            continue
        try:
            tree = ast.parse("".join(cell["source"]))
        except SyntaxError:
            opaque.append(index)
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imports.update(item.name for item in node.names)
            elif isinstance(node, ast.ImportFrom):
                imports.add(node.module or ".")
            elif isinstance(node, ast.Call):
                calls.add(ast.unparse(node.func))
    return {"imports": sorted(imports), "calls": sorted(calls), "opaque": opaque}


def plan(overrides=None):
    overrides = overrides or {}
    changed = set(subprocess.check_output(["git", "diff", "--name-only", "-z", BASE, "--", "*.ipynb"]).decode().split("\0")) | set(overrides)
    inventory = {}
    unknown = []

    def audit(name, nb, payload):
        info = inventory[name] = inspect_notebook(nb)
        info["code"] = sum(bool("".join(c["source"]).strip()) for c in payload["cells"])
        info["writes"] = GENERATORS.get(name, [])
        info["reads"] = [EARTH] if name.startswith("Chapter13/") and name in BOOK else []
        info["consumes"] = sorted({Path(asset).name for assets in GENERATORS.values() for asset in assets if any(Path(asset).name in "".join(c["source"]) for c in nb["cells"] if c["cell_type"] != "code")})
        if name not in BOOK:
            info["policy"] = "shared auxiliary"
            if name in changed:
                unknown.append(name)
            return nb
        signature = footprint(payload)
        if name in changed:
            reviewed = "3ed1c39667dbd0e59e0ee81f9a40d285b2e1d62b" if name == "Chapter05/newtons-laws.ipynb" else BASE
            prior = json.loads(subprocess.check_output(["git", "show", reviewed + ":" + name]))
            if footprint(execution_payload(prior)) != signature:
                unknown.append(name)
        info["policy"] = "regenerate" if name in GENERATORS else "native"
        return signature

    result = isolation_identity(audit, overrides)
    unknown.extend(sorted(BOOK - inventory.keys()))
    result.update(inventory=inventory, unknown=sorted(unknown))
    return result


def prepare():
    data = plan()
    for name, info in data["inventory"].items():
        io = [c for c in info["calls"] if c.split(".")[-1].startswith(("open", "load", "read", "imread", "save", "write", "get", "exists", "mkdir", "to_csv", "system", "run", "exec", "url"))]
        print(name, info["policy"], info["code"], "IO", io, "opaque", info["opaque"], "references", info["consumes"])
    print("Changed file dependencies (disable restoration):", data["unknown"])
    run_trial = not data["unknown"] and subprocess.call(["git", "diff", "--quiet", "HEAD^", "HEAD", "--", "tools/preview_notebook_cache.py", "tools/notebook_cache_key.py"]) != 0
    if run_trial:
        candidate, nb = trial_inputs(data)
        Path("_build").mkdir(exist_ok=True)
        Path("_build/cache-trial.json").write_text(json.dumps([candidate, nb]))
    REPORT.write_text(json.dumps(data, indent=2, sort_keys=True))
    with open(os.environ["GITHUB_OUTPUT"], "a") as stream:
        print("namespace=" + data["namespace"], file=stream)
        print("key=" + data["namespace"] + "-" + data["exact"], file=stream)
        print("safe=" + str(not data["unknown"]).lower(), file=stream)
        print("trial=" + str(run_trial).lower(), file=stream)


def prune(folder, data):
    if not folder.exists():
        return
    try:
        manifest = json.loads((folder / MANIFEST).read_text())
        if data["unknown"] or manifest["namespace"] != data["namespace"]:
            raise ValueError("unverified shared inputs")
        cache = get_cache(str(folder))
        for record in cache.list_cache_records():
            name = manifest["records"].get(str(record.pk))
            if name not in BOOK or name in GENERATORS or manifest["notebooks"][name] != data["notebooks"][name] or not Path(record.uri).as_posix().endswith("/" + name):
                print("Evict", record.pk, name)
                cache.remove_cache(record.pk)
            else:
                cache.get_cache_bundle(record.pk)
                print("Retain", record.pk, name)
    except Exception as exc:
        print("Discard unusable cache:", exc)
        shutil.rmtree(folder)


def stage_plotly():
    """Sphinx copies _static but omits Plotly's notebook-relative iframe."""
    root = Path("_build/html")
    page = root / "Chapter10/fixed-axis-rotation.html"
    html = page.read_text()
    frames = set(re.findall(r'<iframe\b[^>]*\bsrc=["\'](iframe_figures/figure_[0-9]+\.html)["\']', html))
    omega = Path("_static/plotly/omega_3d.html")
    if not frames or "../" + str(omega) not in html:
        raise RuntimeError("Chapter 10 Plotly references changed")
    for source in [omega, *(Path("Chapter10") / frame for frame in sorted(frames))]:
        target = root / source
        if not source.is_file() or source.is_symlink() or not source.stat().st_size:
            raise RuntimeError("Missing Plotly source " + str(source))
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
        if target.read_bytes() != source.read_bytes():
            raise RuntimeError("Plotly copy mismatch")
        print("Staged Plotly output", target, target.stat().st_size)


def seal(data):
    log = Path("build.log").read_text()
    for name, patterns in GENERATORS.items():
        if name + ": Executed notebook in" not in log:
            raise RuntimeError("Expected fresh execution of " + name)
        for pattern in patterns:
            if not any(p.is_file() and p.stat().st_size for p in Path(".").glob(pattern)):
                raise RuntimeError("Missing generated output " + pattern)
    stage_plotly()
    records = {}
    for record in get_cache(str(CACHE)).list_cache_records():
        records[str(record.pk)] = Path(record.uri).resolve().relative_to(Path.cwd()).as_posix()
    manifest = {key: data[key] for key in ("namespace", "notebooks")}
    (CACHE / MANIFEST).write_text(json.dumps(dict(manifest, records=records), sort_keys=True))


def trial_inputs(data):
    """Use a separate book, native cache copy and fresh output tree."""
    nb = json.loads(Path(HOMEWORK).read_text())
    for cell in nb["cells"]:
        if cell["cell_type"] == "code":
            cell["source"] = "".join(cell["source"]).replace("d1 = 120.0", "d1 = 180.0").splitlines(True)
    candidate = plan({HOMEWORK: nb})
    changed = {n for n, value in candidate["notebooks"].items() if value != data["notebooks"][n]}
    if changed != {HOMEWORK} or candidate["unknown"] or candidate["namespace"] != data["namespace"] or candidate["exact"] == data["exact"]:
        raise RuntimeError("Unsafe trial identity")
    return candidate, nb


def trial():
    candidate, nb = json.loads(Path("_build/cache-trial.json").read_text())
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        shutil.copytree(CACHE, root / CACHE)
        prune(root / CACHE, candidate)
        for name in [HOMEWORK, *CONTROLS]:
            (root / name).parent.mkdir(exist_ok=True)
            shutil.copyfile(name, root / name)
        (root / HOMEWORK).write_text(json.dumps(nb))
        (root / "_config.yml").write_text("title: Reuse test\nexecute:\n  execute_notebooks: cache\n  allow_errors: false\n")
        (root / "_toc.yml").write_text("format: jb-book\nroot: index\nchapters:\n" + "".join("- file: " + n + "\n" for n in [HOMEWORK, *CONTROLS]))
        (root / "index.md").write_text("# Cache test\n")
        run = subprocess.run(["jupyter-book", "build", ".", "--all"], cwd=root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        Path("notebook-reuse.log").write_text(run.stdout)
        print("\n".join(line for line in run.stdout.splitlines() if ".ipynb: " in line and "[mystnb]" in line))
        run.check_returncode()
        for name in CONTROLS:
            if name + ": Using cached notebook:" not in run.stdout:
                raise RuntimeError("Native reuse missing for " + name)
        if HOMEWORK + ": Executed notebook in" not in run.stdout or "6.00 m/s" not in (root / "_build/html" / Path(HOMEWORK).with_suffix(".html")).read_text():
            raise RuntimeError("Changed notebook failed numerical test")
        print("Native reuse passed: two controls cached, homework recomputed at 6.00 m/s")


if __name__ == "__main__":
    action = sys.argv[1]
    if action == "prepare":
        prepare()
    else:
        data = json.loads(REPORT.read_text())
        if action == "prune":
            prune(CACHE, data)
        elif action == "seal":
            seal(data)
        elif action == "trial":
            trial()
        else:
            raise ValueError(action)
