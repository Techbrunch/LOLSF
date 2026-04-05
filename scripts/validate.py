#!/usr/bin/env python3
"""
YAML schema validator for LOLSensitiveFiles entries.
Usage: python validate.py <file.yml> [file2.yml ...]
       python validate.py --all    # Validate all entries in yml/
"""

import sys
import os
import yaml
import re
from pathlib import Path

VALID_PLATFORMS = {"Windows", "Linux", "macOS"}


class ValidationError:
    def __init__(self, field, message):
        self.field = field
        self.message = message

    def __str__(self):
        return f"  [{self.field}] {self.message}"


def validate_entry(filepath):
    errors = []

    try:
        with open(filepath, "r") as f:
            data = yaml.safe_load(f)
    except yaml.YAMLError as e:
        return [ValidationError("YAML", f"Parse error: {e}")]
    except FileNotFoundError:
        return [ValidationError("File", f"Not found: {filepath}")]

    if not isinstance(data, dict):
        return [ValidationError("Root", "File must contain a YAML mapping")]

    # Required top-level fields
    required_fields = [
        "Name", "Description", "Author", "Created",
        "Paths"
    ]

    for field in required_fields:
        if field not in data or data[field] is None:
            errors.append(ValidationError(field, "Required field is missing or empty"))

    # Validate Paths
    if "Paths" in data and data["Paths"]:
        if not isinstance(data["Paths"], dict):
            errors.append(ValidationError("Paths", "Must be a dict (platform-keyed dictionary)"))
        else:
            # Check that all keys are valid platforms
            for platform_key in data["Paths"].keys():
                if platform_key not in VALID_PLATFORMS:
                    errors.append(ValidationError(f"Paths.{platform_key}", f"Invalid platform. Must be one of: {VALID_PLATFORMS}"))

            # Check that each platform's value is a non-empty list of strings
            for platform_key, path_list in data["Paths"].items():
                if not isinstance(path_list, list):
                    errors.append(ValidationError(f"Paths.{platform_key}", "Value must be a list of paths"))
                elif len(path_list) == 0:
                    errors.append(ValidationError(f"Paths.{platform_key}", "Path list cannot be empty"))
                else:
                    for i, path in enumerate(path_list):
                        if not isinstance(path, str):
                            errors.append(ValidationError(f"Paths.{platform_key}[{i}]", "Each path must be a string"))
                        elif not path:
                            errors.append(ValidationError(f"Paths.{platform_key}[{i}]", "Path cannot be empty"))

    return errors


def find_all_yml_files():
    yml_dir = Path(__file__).parent.parent / "yml"
    return sorted(yml_dir.glob("*.yml"))


def main():
    if len(sys.argv) < 2:
        print("Usage: python validate.py <file.yml> [file2.yml ...]")
        print("       python validate.py --all")
        sys.exit(1)

    if sys.argv[1] == "--all":
        files = find_all_yml_files()
        if not files:
            print("No YML files found in yml/ directory")
            sys.exit(1)
    else:
        files = [Path(f) for f in sys.argv[1:]]

    total_errors = 0
    total_files = 0

    for filepath in files:
        total_files += 1
        errors = validate_entry(filepath)

        if errors:
            print(f"\nFAIL: {filepath}")
            for error in errors:
                print(str(error))
            total_errors += len(errors)
        else:
            print(f"  OK: {filepath}")

    print(f"\n{'='*50}")
    print(f"Files checked: {total_files}")
    print(f"Total errors:  {total_errors}")

    if total_errors > 0:
        print("VALIDATION FAILED")
        sys.exit(1)
    else:
        print("ALL CHECKS PASSED")
        sys.exit(0)


if __name__ == "__main__":
    main()
