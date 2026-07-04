import os
import sys

# -- Project Information -----------------------------------------------------

project = 'Dat'
copyright = '2026, Hadi Mottale'
author = 'Hadi Mottale'

# Dynamic version reading from VERSION file in project root

base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
version_file = os.path.join(base_dir, 'VERSION')

try:
    with open(version_file, 'r') as f:
        content = f.read().strip()
        release = content.split('"')[1] if 'echo "' in content else content
except Exception as e:
    print(f"DEBUG: Error reading VERSION from {version_file}: {e}")
    release = '0.0.1'

version = release
release = release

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
