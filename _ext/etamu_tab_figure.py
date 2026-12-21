from docutils import nodes
from docutils.parsers.rst import directives
from sphinx.util.docutils import SphinxDirective

class TabFigure(SphinxDirective):
    has_content = True
    option_spec = {"label": directives.unchanged_required, "caption": directives.unchanged_required}

    def run(self):
        figure = nodes.figure(classes=["etamu-wide-figure"])
        self.set_source_info(figure)
        figure["names"].append(nodes.fully_normalize_name(self.options["label"]))
        self.state.document.note_explicit_target(figure)
        self.state.nested_parse(self.content, self.content_offset, figure)
        caption_nodes, messages = self.state.inline_text(self.options["caption"], self.lineno)
        figure += nodes.caption("", "", *caption_nodes)
        figure.extend(messages)
        return [figure]

def setup(app):
    app.add_directive("etamu-tab-figure", TabFigure)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
