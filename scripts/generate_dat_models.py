# This script serves as the primary code generator for the Dataist ecosystem,
# responsible for transforming standardized JSON schemas into type-safe Dart
# model classes. By automating model instantiation and JSON serialization,
# it ensures consistent data structures across client applications and reduces
# the risk of manual implementation errors during development.

import json
import os
import glob


def generate_dart_models():
    """Reads JSON schemas and generates corresponding Dart model classes."""
    output_dir = 'generated/dart'
    os.makedirs(output_dir, exist_ok=True)

    # Iterate through all JSON files in the schema directory
    for schema_path in glob.glob('schema/*.json'):
        with open(schema_path, 'r') as f:
            schema = json.load(f)

        class_name = schema['title']
        properties = schema.get('properties', {})

        # Start building Dart class
        dart_code = f"class {class_name} {{\n"

        # Define fields
        for prop, details in properties.items():
            d_type = details.get('type', 'string')
            # Map JSON types to Dart types
            dart_type = "String" if d_type == 'string' else (
                "bool" if d_type == 'boolean' else "double")
            dart_code += f"  final {dart_type} {prop};\n"

        # Constructor
        dart_code += f"\n  {class_name}({{\n"
        for prop in properties:
            dart_code += f"    required this.{prop},\n"
        dart_code += "  });\n\n"

        # fromJson factory method
        dart_code += f"  factory {class_name}.fromJson(Map<String, dynamic> json) {{\n"
        dart_code += f"    return {class_name}(\n"
        for prop in properties:
            dart_code += f"      {prop}: json['{prop}'],\n"
        dart_code += "    );\n  }\n}"

        # Write the generated file
        output_file = os.path.join(output_dir, f"{class_name.lower()}.dart")
        with open(output_file, 'w') as f:
            f.write(dart_code)

        print(f"✅ Class {class_name} generated at {output_file}")


if __name__ == "__main__":
    generate_dart_models()
