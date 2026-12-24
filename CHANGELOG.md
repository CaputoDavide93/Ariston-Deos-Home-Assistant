# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

## [0.1.2] - 2026-12-24

### Fixed

- The password fields of the sign-in and re-authentication forms are masked.

## [0.1.1] - 2026-12-24

### Changed

- Docs: version 0.1.0 is confirmed working against the live Ariston Clima cloud with a real Deos 16S NET (on and off, target humidity, current humidity, a run timer, tank full). Preset and mode numbers other than these follow the Midea convention and are not all confirmed.

## [0.1.0] - 2026-12-18

### Added

- `button` platform: four one-button presets (Laundry, Everyday, Boost, Switch Off), defined in `PRESETS` in `api.py`. Mode numbers follow the Midea convention and are not all confirmed on a live Deos.
- `scripts/probe.py`, a read-only diagnostic: logs in to the Ariston Clima cloud on the EU and then the US server, lists the appliances, asks for the local token and key, and sends one status query. It prints a plain verdict.
- README: why the integration exists, that it covers the Deos range, an architecture diagram and an entities diagram (`tools/gen_diagram.py`), a brand icon and a social preview image.
- Marketplace readiness: brand icons in `custom_components/ariston_deos/brand/`, `icons.json` for the preset buttons, a code owner and `integration_type` in the manifest, and hassfest, HACS validation and test workflows.
- Repository scaffolding: README, AGENTS, SECURITY, LICENSE, `hacs.json`.

### Changed

- `scripts/probe.py` probes every dehumidifier on the account, not only the first. With `--save-keys PATH` the first device writes PATH, the next PATH.2 and so on. It stays read-only.
- Lint: `ruff check .` now runs in the Tests workflow with a pinned ruff.
- The dehumidifier entity reports the current humidity, so the card and the more-info dialog show it.
- The device is called "Deos", not "Deos 16S NET": the integration offers every Deos on the account.

### Fixed

- A status poll and a command can no longer interleave: the device lookup, the refresh and the state snapshot now run under one lock.
- A failed cloud call now drops the session, so the next poll logs in again instead of reusing it. The entities stayed unavailable after the unit was unplugged until the integration was reloaded.
- `scripts/probe.py`: the cloud status step goes through the library's `LanDevice.refresh` (correct `5A5A` envelope) and passes only on a fresh status payload; errors print only the exception class and a numeric code; the email prompt is hidden; `--save-keys` creates a 0600 file, refuses symlinks and existing files unless `--force`; a failed appliance list gives an undetermined verdict, not "no dehumidifier".
- README: HACS cannot install from a private repository, so manual copy is documented.
