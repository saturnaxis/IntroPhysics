"""Move explicitly marked notebook verification cells into native design dropdowns."""
import json
import re
from pathlib import Path
from docutils import nodes
from sphinx.errors import SphinxError
from sphinx.util.docutils import SphinxDirective

MARKER = "etamu-verification-cell-placeholder"


class VerificationCell(SphinxDirective):
    has_content = False
    required_arguments = 1

    def run(self):
        key = self.arguments[0]
        if not re.fullmatch(r"[a-z][a-z0-9-]*", key):
            raise self.error("Expected a semantic verification identifier")
        marker = nodes.container(classes=[MARKER], verification_id=key)
        self.set_source_info(marker)
        return [marker]


KEY = "etamu_verification_id"


def validate_source(cells):
    markers, targets = {}, {}
    for i, cell in enumerate(cells):
        source = "".join(cell.get("source", ""))
        if cell["cell_type"] == "markdown":
            for key in re.findall(r"^\s*`{3,}\{etamu-verification-cell\}\s+([a-z][a-z0-9-]*)\s*$", source, re.M):
                if key in markers:
                    raise SphinxError(f"Duplicate source marker {key}")
                markers[key] = i
        metadata = cell.get("metadata", {})
        if KEY in metadata:
            key = metadata[KEY]
            if not isinstance(key, str) or not re.fullmatch(r"[a-z][a-z0-9-]*", key):
                raise SphinxError(f"Invalid verification metadata at {i}")
            if cell["cell_type"] != "code" or key in targets:
                raise SphinxError(f"Wrong-type or duplicate verification target {key}")
            if set(metadata.get("tags", [])) & {"hide-input", "hide-output", "hide-cell", "remove-input", "remove-output", "remove_input", "remove_output"}:
                raise SphinxError(f"Hidden verification target {key}")
            targets[key] = i
    if markers.keys() != targets.keys():
        raise SphinxError(f"Unpaired verification IDs: {markers}, {targets}")
    for key, i in markers.items():
        j = targets[key]
        if j <= i or any(c["cell_type"] == "code" or
                         (c["cell_type"] == "markdown" and re.search(r"^#{1,6}\s", "".join(c.get("source", "")), re.M))
                         for c in cells[i+1:j]):
            raise SphinxError(f"Verification {key} crosses source boundary: {i} -> {j}")
    return targets


def group_verification_cells(app, doctree):
    markers = [node for node in doctree.findall(nodes.container) if MARKER in node.get("classes", [])]
    cells = [node for node in doctree.findall(nodes.container) if node.get("nb_element") == "cell_code"]
    tagged = [node for node in cells if KEY in node.get("cell_metadata", {})]
    keys = [marker.get("verification_id") for marker in markers]
    target_keys = [node["cell_metadata"][KEY] for node in tagged]
    if sorted(keys) != sorted(target_keys) or len(set(keys)) != len(keys):
        raise SphinxError(f"Unpaired or duplicate rendered IDs: {keys}, {target_keys}")
    expected = None
    if app is not None:
        path = Path(app.env.doc2path(app.env.docname))
        if path.suffix == ".ipynb":
            expected = validate_source(json.loads(path.read_text(encoding="utf-8"))["cells"])
            if set(expected) != set(keys):
                raise SphinxError(f"Source/rendered mismatch in {path}: {expected}, {keys}")
        elif keys:
            raise SphinxError(f"Verification marker outside notebook: {path}")
    for marker in markers:
        # The marker must be inside the explicitly designated native dropdown.
        ancestor = marker.parent
        while ancestor is not None and not (ancestor.get("design_component") == "dropdown" and "etamu-verification-dropdown" in ancestor.get("container_classes", [])):
            ancestor = ancestor.parent
        if ancestor is None:
            chain = []
            parent = marker.parent
            while parent is not None:
                chain.append(f"{type(parent).__name__}: component={parent.get('design_component')!r}, classes={parent.get('classes')!r}, container_classes={parent.get('container_classes')!r}")
                parent = parent.parent
            raise SphinxError("Verification cell marker outside computational dropdown: " + " -> ".join(chain))
        key = marker["verification_id"]
        candidates = [node for node in tagged if node["cell_metadata"][KEY] == key]
        if len(candidates) != 1:
            raise SphinxError(f"Verification {key}: expected one native cell; available={target_keys}")
        cell = candidates[0]
        if expected is not None and cell.get("cell_index") != expected[key]:
            raise SphinxError(f"Verification {key}: source/rendered index mismatch")
        if sum(1 for child in ancestor.findall(nodes.container) if MARKER in child.get("classes", [])) != 1:
            raise SphinxError("Ambiguous verification cell markers in dropdown")
        if sum(1 for other in markers if other.get("verification_id") == key) != 1:
            raise SphinxError(f"Duplicate verification association for cell {key}")
        ordered = list(doctree.findall(nodes.container))
        if ordered.index(cell) <= ordered.index(marker):
            raise SphinxError(f"Verification cell {key} must follow its marker")
        if cell.parent is None or cell.get("hide_mode"):
            raise SphinxError(f"Verification cell {key} detached or hidden")
        cell.parent.remove(cell)
        marker.parent.replace(marker, cell)



def setup(app):
    app.add_directive("etamu-verification-cell", VerificationCell)
    app.connect("doctree-read", group_verification_cells)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
