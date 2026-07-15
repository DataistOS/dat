# Bon is the central event bus protocol for the Dataist ecosystem, designed to provide
# type-safe, schema-driven communication across distributed services. This script
# automates the generation of event models for Go and Dart by processing standardized
# JSON schemas, ensuring strict protocol adherence and consistency between the
# communication layer and the underlying data models.

import json
import os
from jinja2 import Template

# Define templates for different languages
GO_TEMPLATE = """package events

type {{ class_name }} struct {
{%- for field, details in properties.items() %}
    {{ field|title }} {{ go_type_map[details.type] }} `json:"{{ field }}"`
{%- endfor %}
}
"""

DART_TEMPLATE = """class {{ class_name }} {
{%- for field, details in properties.items() %}
    final {{ dart_type_map[details.type] }} {{ field }};
{%- endfor %}

    {{ class_name }}({
{%- for field, details in properties.items() %}
        required this.{{ field }},
{%- endfor %}
    });
}
"""

# Mapping JSON types to language specific types
GO_TYPE_MAP = {"string": "string", "number": "float64", "integer": "int", "boolean": "bool"}
DART_TYPE_MAP = {"string": "String", "number": "double", "integer": "int", "boolean": "bool"}

def generate():
    events_dir = 'events'
    output_go = 'generated/bon-go'
    output_dart = 'generated/bon-dart'

    for path in [output_go, output_dart]:
        if not os.path.exists(path):
            os.makedirs(path)

    for root, dirs, files in os.walk(events_dir):
        for file in files:
            if file.endswith('.json'):
                file_path = os.path.join(root, file)
                with open(file_path, 'r') as f:
                    schema = json.load(f)

                class_name = ''.join(x.capitalize() for x in file.split('.')[0].split('_'))

                # Generate Go files
                go_content = Template(GO_TEMPLATE).render(
                    class_name=class_name,
                    properties=schema.get('properties', {}),
                    go_type_map=GO_TYPE_MAP
                )
                with open(os.path.join(output_go, f"{file.split('.')[0]}.go"), 'w') as f:
                    f.write(go_content)

                # Generate Dart files
                dart_content = Template(DART_TEMPLATE).render(
                    class_name=class_name,
                    properties=schema.get('properties', {}),
                    dart_type_map=DART_TYPE_MAP
                )
                with open(os.path.join(output_dart, f"{file.split('.')[0]}.dart"), 'w') as f:
                    f.write(dart_content)

if __name__ == "__main__":
    generate()