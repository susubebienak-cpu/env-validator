#!/usr/bin/env python3
"""
Env Validator — Validate .env files against .env.example template.
"""

import sys
import argparse
from pathlib import Path


def parse_env_file(filepath):
    """Parse .env file into dict of key -> value."""
    entries = {}
    if not Path(filepath).exists():
        return entries
    for line in Path(filepath).read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" in line:
            key, _, value = line.partition("=")
            entries[key.strip()] = value.strip().strip("\"'")
    return entries


def validate(env_path, example_path):
    """Validate env against example."""
    env = parse_env_file(env_path)
    example = parse_env_file(example_path)

    issues = {"missing": [], "empty": [], "extra": [], "valid": []}

    for key in example:
        if key not in env:
            issues["missing"].append(key)
        elif not env[key]:
            issues["empty"].append(key)
        else:
            issues["valid"].append(key)

    for key in env:
        if key not in example:
            issues["extra"].append(key)

    return issues


def main():
    parser = argparse.ArgumentParser(description="Validate .env against .env.example")
    parser.add_argument("--env", default=".env", help="Path to .env file")
    parser.add_argument("--example", default=".env.example", help="Path to .env.example")
    parser.add_argument("--strict", action="store_true", help="Fail on any issue")
    args = parser.parse_args()

    if not Path(args.example).exists():
        sys.exit(f"Template not found: {args.example}")

    issues = validate(args.env, args.example)

    print(f"\n🔍 Env Validation: {args.env} vs {args.example}\n")

    if issues["missing"]:
        print(f"❌ Missing ({len(issues['missing'])}):")
        for k in issues["missing"]:
            print(f"   {k}")

    if issues["empty"]:
        print(f"\n⚠️  Empty ({len(issues['empty'])}):")
        for k in issues["empty"]:
            print(f"   {k}")

    if issues["extra"]:
        print(f"\n➕ Extra (not in template) ({len(issues['extra'])}):")
        for k in issues["extra"]:
            print(f"   {k}")

    print(f"\n✅ Valid: {len(issues['valid'])}/{len(issues['valid']) + len(issues['missing']) + len(issues['empty'])}")

    if args.strict and (issues["missing"] or issues["empty"]):
        sys.exit(1)


if __name__ == "__main__":
    main()
