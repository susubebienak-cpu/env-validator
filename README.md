# Env Validator

Validate `.env` files against `.env.example` templates. Catch missing or empty variables before deployment.

## Usage

```bash
python3 validator.py
python3 validator.py --env .env.production --example .env.example
python3 validator.py --strict   # exit code 1 on issues
```

## Features

- Detect missing variables
- Detect empty values
- Report extra variables not in template
- Strict mode for CI/CD pipelines
