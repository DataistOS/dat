.PHONY: build clean generate-events

# Build all
build: generate-events
	@echo "--- Generating Data Models and Docs ---"
	python3 scripts/generate_dat_docs.py
	python3 scripts/generate_dat_models.py
	@echo "--- Building Multiversion HTML Documentation ---"
	$(MAKE) -C docs html

# Use a distinct name to avoid conflict with the directory name
generate-events:
	@echo "--- Generating Bon Events ---"
	python3 scripts/generate_bon_events.py
	python3 scripts/generate_event_docs.py

clean:
	@echo "--- Cleaning build artifacts ---"
	rm -rf docs/build
	rm -rf generated/*
	rm -rf docs/source/models/*.md
	rm -rf docs/source/events/*.md