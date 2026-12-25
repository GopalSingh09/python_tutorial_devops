# Part 0: JSON, YAML and CSV: What Is the Difference?

All three formats store data, but they organise it differently.

## JSON

**JSON (JavaScript Object Notation)** stores data as objects, key-value pairs, arrays and nested structures.

```json
{
    "app": "payment-service",
    "environment": "development",
    "replicas": 2
}
```

JSON is useful for:
- Structured application data.
- Data exchanged between applications and APIs.
- Data with nested objects and lists.
- Settings that need to be read by software.

Common extension: `.json`

Python support: built-in `json` module.

## YAML

**YAML** is a human-friendly format often used for configuration.

```yaml
app: payment-service
environment: development
replicas: 2
```

YAML is useful for:
- Configuration that people need to read and edit.
- Nested settings and lists.
- Docker Compose, Kubernetes and CI/CD configuration.
- Configuration files that benefit from comments.

Common extensions: `.yaml` and `.yml`

Python support: PyYAML package. Install it with `python -m pip install pyyaml`.

## CSV

**CSV (Comma-Separated Values)** stores information in rows and columns. Each line normally represents one record, and commas separate the values.

```csv
app,environment,replicas
payment-service,development,2
inventory-service,staging,3
```

CSV is useful for:
- Tables and lists of records.
- Server inventories, user lists and job results.
- Reports that need to open in Excel or other spreadsheet tools.
- Data where each record has the same columns.

Common extension: `.csv`

Python support: built-in `csv` module.

## Quick comparison

| Feature | JSON | YAML | CSV |
|---|---|---|---|
| Main structure | Objects and arrays | Key-value pairs, lists and nested sections | Rows and columns |
| Best suited for | Structured data and APIs | Human-readable configuration | Tables and reports |
| Nested data | Yes | Yes | Not naturally |
| Comments | No | Yes, using `#` | No standard comment format |
| Spreadsheet-friendly | Not usually | Not usually | Yes |
| Python support | Built-in `json` | PyYAML package | Built-in `csv` |
| Common extensions | `.json` | `.yaml`, `.yml` | `.csv` |

## Which format should you choose?

| Situation | Good choice | Reason |
|---|---|---|
| Store application settings with nested database details | JSON or YAML | Both support nested structures |
| Create a Kubernetes configuration | YAML | Commonly used for Kubernetes manifests |
| Exchange structured data with an API | JSON | Widely used by web APIs |
| Store a list of servers with name, IP and status | CSV | The records fit naturally into columns |
| Export a report for Excel | CSV | Spreadsheet-friendly |
| Store settings people will edit and explain with comments | YAML | Readable and supports comments |

**Easy way to remember:**
- JSON: structured data for applications and APIs.
- YAML: readable configuration for people and DevOps tools.
- CSV: table-like data for lists, records and reports.

There is no format that is always best. Choose based on the structure of the data and how it will be used.

---