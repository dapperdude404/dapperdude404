"""Render the profile's daily editorial billboard without external services.

The copy is authored marketing/editorial material, not a claim of live project status.
Every calendar day in Asia/Kolkata picks one of seven brand themes. Safe for cron.
"""
from datetime import date, datetime
from html import escape
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
SPOTLIGHT_PATH = ROOT / "assets" / "daily-spotlight.svg"

# These phrases are capability themes, not measured achievements or release claims.
CAMPAIGNS = (
    ("BUILD REAL AI.", "From local inference experiments to practical intelligence.", "EDGE INTELLIGENCE", "OCTO AI"),
    ("MAKE IDEAS SHIP.", "Concept, interface, API, validation, documented delivery.", "PRODUCT ENGINEERING", "PRODUCT LAB"),
    ("RESEARCH WITH EVIDENCE.", "Models, data provenance, reproducibility and transparent limits.", "APPLIED RESEARCH", "RESEARCH LAB"),
    ("DESIGN FOR PEOPLE.", "Accessible workflows, crisp interfaces and useful software.", "PRODUCT EXPERIENCE", "UX / UI"),
    ("THINK IN SYSTEMS.", "Interfaces, backend, persistence, security and observability.", "FULL-STACK SYSTEMS", "ENGINEERING"),
    ("AUTOMATE WITH CARE.", "Repeatable builds, testable changes and guarded deployments.", "AUTOMATION", "BUILD PIPELINE"),
    ("KEEP LEARNING. BUILD BETTER.", "Experiment, benchmark, document, improve and repeat.", "ENGINEERING CULTURE", "WORKBENCH"),
)
EPOCH = date(2026, 1, 1)


def campaign_for(day: date):
    if not isinstance(day, date):
        raise TypeError("day must be a date")
    return CAMPAIGNS[(day.toordinal() - EPOCH.toordinal()) % len(CAMPAIGNS)]


def render(day: date) -> str:
    headline, subline, topic, label = (escape(value) for value in campaign_for(day))
    day_label = day.strftime("%d %b %Y").upper()
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="170" viewBox="0 0 1200 170" role="img" aria-labelledby="title desc">
<title id="title">Daily studio spotlight for {day_label}: {headline}</title>
<desc id="desc">A curated daily editorial theme for the Aryan Sengar engineering portfolio. Date in IST.</desc>
<defs>
  <linearGradient id="bg" x2="1" y2="1"><stop stop-color="#102235"/><stop offset=".55" stop-color="#17294a"/><stop offset="1" stop-color="#24173e"/></linearGradient>
  <linearGradient id="a" x2="1"><stop stop-color="#57eade"/><stop offset=".5" stop-color="#87b9ff"/><stop offset="1" stop-color="#c39aff"/></linearGradient>
  <pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#70a5cf" opacity=".19"/></pattern>
</defs>
<rect width="1200" height="170" rx="16" fill="url(#bg)"/><rect width="1200" height="170" rx="16" fill="url(#dots)"/>
<rect x="25" y="20" width="180" height="25" rx="12" fill="#254b57"/>
<circle cx="41" cy="32.5" r="4.4" fill="#6bf9d2"/>
<text x="55" y="37" font-family="Arial,sans-serif" font-size="12" font-weight="bold" fill="#afffed" letter-spacing="1.3">DAILY SPOTLIGHT</text>
<text x="26" y="105" font-family="Arial,sans-serif" font-size="43" font-weight="800" letter-spacing="1" fill="#f6f8ff">{headline}</text>
<text x="27" y="137" font-family="Arial,sans-serif" font-size="16" fill="#bdcee4">{subline}</text>
<rect x="835" y="24" width="338" height="123" rx="12" fill="#071321" fill-opacity=".57" stroke="#5a688e" stroke-opacity=".75"/>
<text x="858" y="55" font-family="monospace" font-size="13" fill="#72ecdf" letter-spacing="1.5">TODAY'S FOCUS  /  {day_label}</text>
<text x="858" y="91" font-family="Arial,sans-serif" font-size="21" font-weight="bold" fill="#f7f8ff">{topic}</text>
<rect x="857" y="109" width="275" height="2" rx="1" fill="url(#a)"/>
<text x="858" y="131" font-family="monospace" font-size="12" fill="#bba5ff">{label}  /  DAPPERDUDE404</text>
<rect x="1" y="1" width="1198" height="168" rx="15" fill="none" stroke="#546885" stroke-opacity=".8"/>
</svg>
'''


def main():
    day = datetime.now(ZoneInfo("Asia/Kolkata")).date()
    SPOTLIGHT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write only when the rendered day/theme changes to avoid unnecessary commits.
    output = render(day)
    if not SPOTLIGHT_PATH.exists() or SPOTLIGHT_PATH.read_text(encoding="utf-8") != output:
        SPOTLIGHT_PATH.write_text(output, encoding="utf-8")


if __name__ == "__main__":
    main()
