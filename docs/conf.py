"""Settings of the documentation, see https://www.sphinx-doc.org/en/master/usage/configuration.html."""

import sys
from datetime import date
from importlib.metadata import version as installed_version
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "_ext"))

project = "usos-api"
author = "Antoni Czaplicki"
copyright = f"2024-{date.today().year}, {author}"
release = version = installed_version("usos-api")

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.intersphinx",
    "sphinx.ext.viewcode",
    "sphinx_autodoc_typehints",
    "sphinx_copybutton",
    "api_pages",
]
exclude_patterns = ["_build"]
nitpicky = True  # Report every link inside the documentation that leads nowhere
intersphinx_mapping = {"python": ("https://docs.python.org/3", None)}

autodoc_class_signature = "mixed"
autodoc_typehints_format = "short"
python_use_unqualified_type_names = True
python_maximum_signature_line_length = 80
toc_object_entries_show_parents = "hide"
typehints_defaults = "comma"
always_use_bars_union = True

html_theme = "furo"
html_title = f"usos-api {release}"
html_static_path = ["_static"]
html_extra_path = ["_extra"]
html_css_files = ["custom.css"]
html_copy_source = False
html_show_sphinx = False
pygments_style = "friendly"
pygments_dark_style = "github-dark"
html_theme_options = {
    "source_repository": "https://github.com/Antoni-Czaplicki/usos-api/",
    "source_branch": "master",
    "source_directory": "docs/",
    "light_css_variables": {
        "color-brand-primary": "#0b5c4b",
        "color-brand-content": "#0b6e59",
        "color-brand-visited": "#0b6e59",
    },
    "dark_css_variables": {
        "color-brand-primary": "#5cc8ae",
        "color-brand-content": "#5cc8ae",
        "color-brand-visited": "#5cc8ae",
    },
}
