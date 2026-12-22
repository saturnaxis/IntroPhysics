from pathlib import Path
from html import escape
from shutil import copyfile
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

class PublishedFigureImage(SphinxDirective):
    """Explicitly publish local SVGs, independent of nested MyST image collection."""
    required_arguments = 1
    option_spec = {"class": directives.class_option, "alt": directives.unchanged_required}

    def run(self):
        source = self.arguments[0].lstrip("/")
        path = Path(source)
        if path.parent.as_posix() != "Chapter01" or path.suffix != ".svg":
            raise self.error("Expected a Chapter01 SVG source path")
        if not (Path(self.env.srcdir) / path).is_file():
            raise self.error(f"Missing source figure: {source}")
        self.env.note_dependency(source)
        # Keep a native image node for non-HTML builders; HTML uses explicit static URLs.
        image = nodes.image(uri="/" + source, alt=self.options["alt"],
                            classes=self.options.get("class", []))
        image["etamu_published_svg"] = source
        self.set_source_info(image)
        return [image]


def publish_figure_images(app, doctree, docname):
    if app.builder.format != "html":
        return
    from sphinx.util.osutil import relative_uri
    for image in list(doctree.findall(nodes.image)):
        source = image.get("etamu_published_svg")
        if not source:
            continue
        url = relative_uri(app.builder.get_target_uri(docname),
                           "_static/chapter01-figures/" + Path(source).name)
        markup = '<img src="{}" alt="{}" class="{}">'.format(
            escape(url, quote=True), escape(image["alt"], quote=True),
            escape(" ".join(image["classes"]), quote=True))
        image.replace_self(nodes.raw("", markup, format="html"))


def copy_figure_images(app, exception):
    if exception is not None or app.builder.format != "html":
        return
    from json import loads
    manifest = loads((Path(app.srcdir) / "Design/chapter01-svg-manifest.json").read_text())
    dest = Path(app.outdir) / "_static/chapter01-figures"
    dest.mkdir(parents=True, exist_ok=True)
    for name in manifest:
        copyfile(Path(app.srcdir) / "Chapter01" / name, dest / name)


def setup(app):
    app.add_directive("etamu-tab-figure", TabFigure)
    app.add_directive("etamu-figure-image", PublishedFigureImage)
    app.connect("doctree-resolved", publish_figure_images)
    app.connect("build-finished", copy_figure_images)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
