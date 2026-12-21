# Configuration file for the Sphinx documentation builder.

# -- Project information

project = 'Colating General Human Language'
copyleft = '2026, David'
author = 'David'

release = '2604-0.002'
version = '0.0.2'

####
# The copyright holder and year(s)
copyright = '<2K~2026, Colating'

# -- General configuration

extensions = [
    'sphinx.ext.todo',
    'sphinx.ext.duration',
    'sphinx.ext.doctest',
    'sphinx.ext.autodoc',
    'sphinx.ext.autosummary',
    'sphinx.ext.intersphinx',
    "myst_parser",
    'sphinx_design',
    'sphinxcontrib.mermaid',
    "sphinx_togglebutton", 
    
]
##"myst_parser",
## 'sphinxcontrib.bibtex', # 引用文献插件。需要首先设置，需要时再说

# 指定支持的源文件后缀
#source_suffix = {
#    '.rst': 'restructuredtext',
#    '.md': 'markdown',
#    '.ipynb': 'jupyter_notebook',
#}
source_suffix = {
    '.md': 'markdown',
    '.rst': 'restructuredtext',
}


intersphinx_mapping = {
#    'python': ('https://docs.python.org/3/', None),
#    'sphinx': ('https://www.sphinx-doc.org/en/master/', None),
}
intersphinx_disabled_domains = ['std']

templates_path = ['_templates']


# Add any paths that contain custom static files (such as style sheets) here,
# relative to this directory. They are copied after the builtin static files,
# so a file named "default.css" will overwrite the builtin "default.css".
html_static_path = ["_static"]
# 在此添加包含自定义静态文件（如样式表）的任何路径，
# 相对于当前目录。它们在内置静态文件之后被复制，
# 因此，一个名为“default.css”的文件将覆盖内置的“default.css”。

## https://docs.readthedocs.io/en/stable/guides/adding-custom-css.html?highlight=font#adding-custom-css-or-javascript-to-sphinx-documentation
## font ng doing....
#html_style = 'css/clgo-theme.css'
html_css_files = ['css/colango_custom.css']

# -- Options for HTML output

## 默认 必须是 sphinx_rtd_theme。
# sphinx_book_theme 由 github工作流在服务器端替换
html_theme = 'sphinx_rtd_theme'
#html_theme = "pydata_sphinx_theme"
#html_theme = "sphinx_book_theme"
####
# 在 conf.py 中添加或修改。关闭显示默认的“View page source ” 显示
html_show_sourcelink = False

#html_theme_options = {
#### https://sphinx-book-theme.readthedocs.io/en/stable/tutorials/get-started.html
#    ...
#    "repository_url": "https://github.com/{your-docs-url}",
#    "use_repository_button": True,
#    ...
    ## pydate
##    "use_download_button": False,
#}


html_title = "Colating Language"

# -- Options for EPUB output
epub_show_urls = 'footnote'




