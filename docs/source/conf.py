# Configuration file for the Sphinx documentation builder.
# Mirrors the configuration used by the CMS documentation at cms2d.readthedocs.io.

import os
import sys

# -- Project information -----------------------------------------------------

project = 'Corps Shoaling Analysis Tool (CSAT)'
copyright = '2025, Coastal Inlets Research Program'
author = 'Rachel Bain, Michael Hartman, Anna Dominique Godfrey, Charlene Sylvester, and Kathryn Smith'
release = '2.6.4'
version = '2.6.4'

# -- General configuration ---------------------------------------------------

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.viewcode',
    'sphinx.ext.napoleon',
    'sphinx_rtd_theme',
]

templates_path = ['_templates']
exclude_patterns = []

# The master toctree document
master_doc = 'index'

# -- Options for HTML output -------------------------------------------------

html_theme = 'sphinx_rtd_theme'

html_theme_options = {
    'logo_only': False,
    'prev_next_buttons_location': 'bottom',
    'style_external_links': False,
    'collapse_navigation': False,
    'sticky_navigation': True,
    'navigation_depth': 4,
    'includehidden': True,
    'titles_only': False,
}

html_static_path = ['_static']
html_css_files = ['custom.css']

# Logo — place a CSAT or CIRP logo at docs/source/_static/csat_logo.png to enable.
# html_logo = '_static/csat_logo.png'

html_show_sourcelink = False

# -- Options for LaTeX output (for PDF generation) --------------------------

latex_elements = {
    'papersize': 'letterpaper',
    'pointsize': '11pt',
}

latex_documents = [
    (master_doc, 'CSAT.tex',
     'Corps Shoaling Analysis Tool (CSAT) Documentation',
     author, 'manual'),
]