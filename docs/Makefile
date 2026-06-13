# Sphinx documentation build configuration
# Optimized for sphinx-multiversion

SPHINXOPTS    ?=
# Use sphinx-multiversion instead of standard sphinx-build
SPHINXBUILD   ?= sphinx-multiversion
SOURCEDIR     = source
BUILDDIR      = build

.PHONY: help Makefile

# Help target
help:
	@$(SPHINXBUILD) -M help "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)

# Catch-all target: route all unknown targets to sphinx-multiversion
%: Makefile
	@$(SPHINXBUILD) -M $@ "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)