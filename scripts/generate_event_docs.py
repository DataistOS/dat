# Generates Markdown documentation for event schemas to be included in Sphinx.
import json
import glob
import os

def generate():
    """Parses JSON event schemas and generates formatted Markdown documentation."""
    output_dir = 'docs/source/events'
    os.makedirs(output_dir, exist_ok=True)

    for schema_path in glob.glob('events/**/*.json', recursive=True):
        with open(schema_path, 'r') as f:
            schema = json.load(f)

        filename = os.path.basename(schema_path).replace('.json', '.md')
        output_path = os.path.join(output_dir, filename)

        with open(output_path, 'w') as f:
            f.write(f"# {schema.get('title', 'Event')}\n\n")
            f.write("## Fields\n\n")
            f.write("| Field | Type |\n")
            f.write("| --- | --- |\n")

            for prop, details in schema.get('properties', {}).items():
                f.write(f"| {prop} | {details.get('type', 'unknown')} |\n")

if __name__ == "__main__":
    generate()