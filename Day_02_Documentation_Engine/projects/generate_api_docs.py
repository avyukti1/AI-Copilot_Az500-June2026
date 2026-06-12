import json
from pathlib import Path


def field_table(fields):
    lines = ["| Field | Type |", "|---|---|"]
    for name, value_type in fields.items():
        lines.append(f"| `{name}` | `{value_type}` |")
    return "\n".join(lines)


def generate_docs(schema):
    lines = [
        f"# {schema['service']}",
        "",
        f"Version: `{schema['version']}`",
        f"Base URL: `{schema['baseUrl']}`",
        "",
        "## Endpoints",
    ]

    for resource in schema["resources"]:
        lines.extend(["", f"### {resource['name']}"])
        for method in resource["methods"]:
            lines.extend([
                "",
                f"#### `{method['verb']} {resource['endpoint']}`",
                "",
                method["description"],
            ])
            if method.get("pathParameters"):
                lines.extend(["", "Path parameters:", "", "| Name | Type | Required |", "|---|---|---|"])
                for parameter in method["pathParameters"]:
                    lines.append(f"| `{parameter['name']}` | `{parameter['type']}` | `{parameter['required']}` |")
            if method.get("requestBody"):
                lines.extend(["", "Request body:", "", field_table(method["requestBody"])])
            lines.extend(["", "Responses:", "", "| Status | Body |", "|---|---|"])
            for response in method["responses"]:
                lines.append(f"| `{response['status']}` | `{response['body']}` |")

    lines.extend(["", "## Models"])
    for model_name, fields in schema["models"].items():
        lines.extend(["", f"### {model_name}", "", field_table(fields)])

    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    schema_path = Path("user_api_schema.json")
    output_path = Path("user_api_docs.md")
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    output_path.write_text(generate_docs(schema), encoding="utf-8")
    print(f"Wrote {output_path}")

