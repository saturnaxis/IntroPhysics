"""Move explicitly marked notebook verification cells into native design dropdowns."""
from docutils import nodes
from sphinx.errors import SphinxError
from sphinx.util.docutils import SphinxDirective

MARKER = "etamu-verification-cell-placeholder"


class VerificationCell(SphinxDirective):
    has_content = False
    required_arguments = 1

    def run(self):
        try:
            index = int(self.arguments[0])
            if index < 0:
                raise ValueError
        except ValueError:
            raise self.error("Expected a nonnegative zero-based notebook cell index")
        marker = nodes.container(classes=[MARKER], verification_cell_index=index)
        self.set_source_info(marker)
        return [marker]


def group_verification_cells(app, doctree):
    markers = [node for node in doctree.findall(nodes.container) if MARKER in node.get("classes", [])]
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
        index = marker.get("verification_cell_index")
        cells = [node for node in doctree.findall(nodes.container)
                 if node.get("nb_element") == "cell_code"]
        candidates = [node for node in cells if node.get("cell_index") == index]
        if len(candidates) != 1:
            raise SphinxError(
                f"Verification cell {index!r}: expected one native code cell; "
                f"found {len(candidates)}; available indices="
                f"{[node.get('cell_index') for node in cells]!r}"
            )
        cell = candidates[0]
        if sum(1 for child in ancestor.findall(nodes.container) if MARKER in child.get("classes", [])) != 1:
            raise SphinxError("Ambiguous verification cell markers in dropdown")
        if sum(1 for other in markers if other.get("verification_cell_index") == index) != 1:
            raise SphinxError(f"Duplicate verification association for cell {index}")
        ordered = list(doctree.findall(nodes.container))
        if ordered.index(cell) <= ordered.index(marker):
            raise SphinxError(f"Verification cell {index} must follow its marker")
        if cell.parent is None or cell.get("hide_mode"):
            raise SphinxError(f"Verification cell {index} detached or hidden")
        cell.parent.remove(cell)
        marker.parent.replace(marker, cell)



def setup(app):
    app.add_directive("etamu-verification-cell", VerificationCell)
    app.connect("doctree-read", group_verification_cells)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
