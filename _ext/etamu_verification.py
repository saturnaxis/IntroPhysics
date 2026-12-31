"""Move explicitly marked notebook verification cells into native design dropdowns."""
from docutils import nodes
from sphinx.errors import SphinxError
from sphinx.util.docutils import SphinxDirective

MARKER = "etamu-verification-cell-placeholder"


class VerificationCell(SphinxDirective):
    has_content = False

    def run(self):
        marker = nodes.container(classes=[MARKER])
        self.set_source_info(marker)
        return [marker]


def group_verification_cells(app, doctree):
    markers = [node for node in doctree.findall(nodes.container) if MARKER in node.get("classes", [])]
    for marker in markers:
        # The marker must be inside the explicitly designated native dropdown.
        ancestor = marker.parent
        while ancestor is not None and "etamu-verification-dropdown" not in ancestor.get("classes", []):
            ancestor = ancestor.parent
        if ancestor is None:
            raise SphinxError("Verification cell marker outside computational dropdown")
        branch = ancestor
        while branch.parent is not None and not isinstance(branch.parent, nodes.section):
            branch = branch.parent
        section = branch.parent
        if section is None:
            raise SphinxError("Verification dropdown outside worked-example section")
        index = section.index(branch)
        if index + 1 >= len(section):
            raise SphinxError("Missing following verification notebook cell")
        cell = section[index + 1]
        if not isinstance(cell, nodes.container) or "cell" not in cell.get("classes", []):
            raise SphinxError("Expected immediately following verification notebook cell")
        section.remove(cell)
        marker.replace_self(cell)


def setup(app):
    app.add_directive("etamu-verification-cell", VerificationCell)
    app.connect("doctree-read", group_verification_cells)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
