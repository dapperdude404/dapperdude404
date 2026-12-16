# Studio V3 — Profile identity and daily broadcast

This repository is the GitHub profile README for [dapperdude404](https://github.com/dapperdude404). This design is a **personal engineering and research portfolio**, not a claim of commercial agency status, client work, certifications or undisclosed achievements.

## Design language

- **Midnight navy + cyan + lavender:** works with GitHub's light and dark themes because the self-hosted vector banners have complete opaque backgrounds.
- **Large lead artwork:** `assets/studio-v3.svg` — self-contained vector art with a developer-lab / OCTO-inspired identity.
- **Daily creative headline:** `assets/daily-spotlight.svg` — a studio billboard. Words are hand-curated editorial themes about engineering capabilities, not automatic releases, quotes or AI-generated claims.
- **Product catalogue:** links to the source or demo for projects actually present in the portfolio.
- **Accessibility:** alternative text, genuine text headings and readable links remain if an SVG fails to render. No automatic music, videos, tracking scripts or simulated counters.

## How daily keywords update

1. `scripts/spotlight.py` selects one of seven editorial messages according to the date in **Asia/Kolkata**.
2. `.github/workflows/arena-v2.yml` runs at approximately **08:47 IST** (03:17 UTC), subject to GitHub Actions scheduling delays.
3. On `main`, the refresh workflow writes `assets/daily-spotlight.svg` and preserves the existing public-only repository/dashboard updater.
4. The workflow commits only if files actually changed; no API keys or third-party services are needed for the spotlight itself.
5. Pull-request workflows only validate—they do not push banner updates, change the public profile or publish anything.

To manually run the generator inside a checked-out clone:

```bash
python3 scripts/spotlight.py
python3 -m unittest discover -s scripts -p 'test_*.py'
python3 -c "import pathlib,xml.etree.ElementTree as ET; [ET.parse(p) for p in pathlib.Path('assets').glob('*.svg')]"
```

To update advertising-style copy, edit `CAMPAIGNS` in `scripts/spotlight.py`. Keep each headline concise enough to fit the 1200px banner. Do not imply that a product is live, released or generating revenue unless independently verified.

The billboard image may be cached by GitHub's image proxy; a new day's artwork can take additional time to appear, even after a successful scheduled commit. Its displayed date makes staleness visible.

## Safety and data

The companion dashboard `scripts/arena.py` reads anonymous **public** GitHub repository/release/event information and filters out private results. It is not total contribution telemetry. Keep the existing private-repo and token-safety unit tests.

No user passwords, OpenAI keys, database URLs, personal contact details or private repository metadata belong in this profile.

## Revision discipline

1. Make improvements on a separate branch and draft PR.
2. Run tests and visually inspect the Markdown and SVG.
3. Do not claim the daily workflow is live until this PR is merged and its first scheduled/manual refresh succeeds.
4. Merge only with the owner's approval; do not change account settings, repo visibility or pinned repositories without explicit approval.
