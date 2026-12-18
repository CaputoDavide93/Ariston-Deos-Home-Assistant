# Contributing

Bug reports, hardware reports and pull requests are welcome.

## Reporting a result from a real Deos

This integration runs against the live Ariston Clima cloud with a real Deos 16S NET, but not every preset mode number is confirmed, and other Deos models are unconfirmed. A report from a working or failing unit helps.

Run the read-only probe with your own login:

```bash
python3 scripts/probe.py
```

It never sends a command and prints no credential, token or key. Open an [issue](https://github.com/CaputoDavide93/Ariston-Deos-Home-Assistant/issues) with:

1. The probe's verdict lines.
2. Your Home Assistant version and the integration version.
3. Whether the unit answered, and which region (EU or US) held the account.

Do not post your email, password, device id, token or key. For a suspected vulnerability, use the private route in [SECURITY.md](SECURITY.md).

## Working on the code

```bash
python3 -m unittest scripts/test_probe.py     # the probe's pure parts
python3 -m unittest discover -s tests -t .    # the integration (some tests skip without Home Assistant)
python3 tools/gen_diagram.py --check          # fails if a diagram is stale
ruff check .                                  # lint, configured in pyproject.toml
```

CI runs the same four commands. After changing a diagram function in `tools/gen_diagram.py`, run `python3 tools/gen_diagram.py` and commit the SVGs.

## Pull requests

- Branch from `main`; commit messages follow conventional commits (`fix:`, `feat:`, `docs:`).
- Add a test for changed behaviour, and an entry under `[Unreleased]` in [CHANGELOG.md](CHANGELOG.md) for anything a user would notice.
- Keep the `ariston_deos` domain, entity ids and the unique ids stable. Renaming them orphans users' entities.
- Never commit credentials, tokens, keys or device ids, not even in a test. Use obviously fake values.
