# This utility automates the generation of technical documentation for the
# Dataist data models by parsing JSON schemas into structured Markdown files.
# It bridges the gap between raw data definitions and human-readable documentation,
# ensuring that the internal schema registry is always synchronized with the
# project's knowledge base and accessible to the development team.

import json
import os
import glob


def generate_model_docs():
    """Reads JSON schemas and generates Markdown documentation files."""
    output_dir = 'docs/source/models'
    os.makedirs(output_dir, exist_ok=True)

    # Process each JSON schema file in the schema directory
    for schema_path in glob.glob('schema/*.json'):
        with open(schema_path, 'r') as f:
            schema = json.load(f)

        # Define output filename and path
        filename = os.path.basename(schema_path).replace('.json', '.md')
        output_path = os.path.join(output_dir, filename)

        # Prepare Markdown content header and table
        lines = [
            f"# {schema.get('title', 'Untitled')}",
            f"\n{schema.get('description', '')}\n",
            "| Field | Type | Description |",
            "| --- | --- | --- |"
        ]

        # Add table rows for each property
        for prop, details in schema.get('properties', {}).items():
            field_type = details.get('type', 'unknown')
            desc = details.get('description', '-')
            lines.append(f"| {prop} | {field_type} | {desc} |")

        # Write the Markdown file
        with open(output_path, 'w') as f:
            f.write("\n".join(lines))

        print(f"✅ Documentation generated for {schema.get('title', 'Model')}")


if __name__ == "__main__":
    generate_model_docs()
