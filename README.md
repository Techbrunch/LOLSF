# LOLSensitiveFiles

**Living Off the Land Sensitive Files** &mdash; A community-curated catalog of sensitive files commonly found on systems that may contain credentials, secrets, tokens, or other data valuable to attackers.

## What is this?

LOLSensitiveFiles (LOLSF) documents files that are commonly left on systems (workstations, servers, containers, cloud instances) and that contain sensitive information such as passwords, API keys, private keys, session tokens, or configuration secrets.

This project is inspired by [LOLBAS](https://lolbas-project.github.io/), [GTFOBins](https://gtfobins.github.io/), and [LOLDrivers](https://www.loldrivers.io/), applying the same structured, community-driven approach to **sensitive file discovery**.

## Why?

During penetration tests, red team engagements, and incident response, practitioners need to quickly identify what sensitive files might exist on a compromised system. Existing resources are scattered across blog posts, wordlists, and tool source code. LOLSF aims to be the single, structured, searchable reference.

## Use cases

- **Red teams / pentesters**: Know exactly what files to look for during post-exploitation
- **Blue teams / defenders**: Understand what files to monitor, protect, and audit
- **DevSecOps**: Identify sensitive files that should never be committed, deployed, or left with weak permissions
- **Compliance / hardening**: Audit systems for exposed credentials and secrets

## Project structure

```
LOLSensitiveFiles/
+-- yml/                  # All entries in a flat directory (platform is a field in each YAML)
|   +-- sam.yml
|   +-- ssh_private_key.yml
|   +-- aws_credentials.yml
|   +-- ...
+-- _templates/
|   +-- YML-Template.yml  # Template for new entries
+-- scripts/
|   +-- validate.py       # YAML schema validation script
+-- .github/
|   +-- ISSUE_TEMPLATE/   # Issue templates for new entries and bugs
|   +-- workflows/        # CI/CD for validation
+-- CONTRIBUTING.md       # How to contribute
+-- LICENSE
+-- README.md
```

Each entry's platform association is derived from the keys in the `Paths` field, allowing a single file to be associated with multiple operating systems without duplication.

## Entry criteria

A file qualifies for LOLSF if it meets **all** of the following:

1. It is commonly found on systems (not a one-off custom file)
2. It contains or may contain sensitive data (credentials, keys, tokens, secrets, PII)
3. It is created by a well-known application, service, or the OS itself
4. An attacker with file-system access could extract useful information from it

## Quick start

Browse all entries in the [yml/](yml/) directory. Each entry's `Paths` field indicates which operating systems it applies to.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines. The short version:

1. Fork this repository
2. Copy `_templates/YML-Template.yml` to the `yml/` directory
3. Rename it to match the sensitive file (e.g., `id_rsa.yml`)
4. Fill in all required fields
5. Submit a pull request

## License

This project is licensed under the GPL-3.0 License - see the [LICENSE](LICENSE) file for details.

## Acknowledgements

Inspired by:

- [LOLBAS Project](https://lolbas-project.github.io/)
- [GTFOBins](https://gtfobins.github.io/)
- [LOLDrivers](https://www.loldrivers.io/)
- [HackTricks](https://book.hacktricks.xyz/)
- [SecLists](https://github.com/danielmiessler/SecLists)

## Disclaimer

This project is intended for **authorized security testing and educational purposes only**. Unauthorized access to computer systems is illegal. Always obtain proper authorization before using this information in any engagement.
