# Contributing to LOLSensitiveFiles

Thanks for your interest in contributing! This project thrives on community input.

## How to contribute

### Adding a new entry

1. **Fork** this repository
2. **Copy** `_templates/YML-Template.yml` to the `yml/` directory
3. **Rename** the file to match the sensitive file you're documenting (e.g., `id_rsa.yml`, `sam.yml`)
4. **Fill in** all required fields (see below)
5. **Submit** a pull request

### File naming convention

- Use the filename of the sensitive file as the YML filename
- If documenting a path pattern, use a descriptive name (e.g., `aws_credentials.yml`, `chrome_login_data.yml`)
- Use lowercase with underscores for multi-word names
- One sensitive file per YML entry

### Required fields

Every entry **must** include:

| Field | Description |
|---|---|
| `Name` | The filename or pattern |
| `Description` | What the file is |
| `Author` | Your name or handle |
| `Created` | Date in YYYY-MM-DD format |
| `Paths` | At least one path with platform specified |

### Paths

All entries go in the `yml/` directory. The platform is derived from the keys in the `Paths` field. Valid platform keys are `Windows`, `Linux`, and `macOS`. A single entry can list multiple platforms — no need to duplicate files.

### Quality checklist

Before submitting, ensure:

- [ ] File is named correctly and placed in `yml/`
- [ ] All required fields are filled in
- [ ] YAML validates without errors (`python scripts/validate.py your_file.yml`)

### Reporting issues

- Use the **New Entry Request** template for suggesting files that should be documented
- Use the **Bug Report** template for errors in existing entries
- Use the **Enhancement** template for suggesting improvements to the schema or project

## Code of conduct

Be respectful and constructive. This project exists to improve security for everyone.
