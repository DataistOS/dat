import os
import sys

# -- Project information -----------------------------------------------------
project = 'Dat'
copyright = '2026, Hadi Mottale'
author = 'Hadi Mottale'
release = '0.1.2'

# -- General configuration ---------------------------------------------------
extensions = [
    'myst_parser',
    'sphinx_design',
    'sphinx_rtd_theme',
    'sphinx_multiversion',  # Added for multiversion support
]

templates_path = ['_templates']
exclude_patterns = []
language = 'fa'

# -- Multiversion configuration ----------------------------------------------
smv_branch_whitelist = r'^(main|heuristic)$'
smv_remote_whitelist = r'^origin$'

# -- Options for HTML output -------------------------------------------------
html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']
html_css_files = ['custom.css']

html_theme_options = {
    'navigation_depth': 4,
    'collapse_navigation': False,
    'style_external_links': True,
}

# Define context variables for templates
html_context = {
    'current_version': 'stable',
    'current_release': release,
    'versions': [('stable', '#')],
    'downloads': [],
}

# Sidebar configuration
html_sidebars = {
    '**': ['searchbox.html', 'navigation.html', 'versions.html']
}

# -- LaTeX Configuration for Persian ------------------------------------------
latex_engine = 'xelatex'
latex_elements = {
    'preamble': r'''
        \usepackage{bidi}
        \setmainfont{DejaVu Sans}
    ''',
}
