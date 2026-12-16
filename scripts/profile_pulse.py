"""Render a rotating editorial studio signal (not activity or business claims)."""
from datetime import date, datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
FOCI = (
    ("ON-DEVICE AI", "Privacy-first models and edge inference"),
    ("MODEL EVALUATION", "Measure quality before claiming accuracy"),
    ("ANDROID ENGINEERING", "Native tooling and user-first UX"),
    ("APPLIED MACHINE LEARNING", "Research translated into products"),
    ("DOCUMENT INTELLIGENCE", "Create, convert, share and print"),
    ("SECURE BY DESIGN", "Consent, control and least privilege"),
    ("FULL-STACK DEVELOPMENT", "From interface to production architecture"),
    ("OPEN-SOURCE WORKFLOWS", "Issues, code review and reproducibility"),
    ("HUMAN-CENTERED AI", "Useful output, honest limitations"),
    ("EXPLAINABLE AI", "Transparent models and evaluation"),
    ("PERFORMANCE ENGINEERING", "Latency, memory and thermal profiling"),
    ("DIGITAL PUBLISHING", "Tools for writers and creators"),
    ("DEVELOPER PRODUCTIVITY", "Automation backed by tests"),
    ("ENGINEERING RESEARCH", "Ideas to measurable experiments"),
)
PROJECTS = (
    ("OCTO AI", "Writing &amp; documents • Offline Android experiments"),
    ("AI BALANCE BUDDY", "Explainable machine-learning research"),
    ("SMARTPLANT AI", "Computer vision research"),
    ("SWAADFOLIO", "Local-first consumer recipe product"),
    ("LAPTOP MANAGER", "Guarded Windows utility prototype"),
    ("BALANCE SHARE", "Privacy-first Android file transfer in development"),
)

def select(day: date):
    """The banner changes by UTC date, not by unverified GitHub activity."""
    slot = day.toordinal()
    return FOCI[slot % len(FOCI)], PROJECTS[slot % len(PROJECTS)]

def render(day: date):
    (topic, caption), (project, detail) = select(day)
    # Project description strings may contain the intentionally encoded &amp; entity.
    safe_topic, safe_caption, safe_project = map(escape, (topic, caption, project))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 174" role="img" aria-labelledby="title desc">
<title id="title">Daily studio focus for {day.isoformat()}</title>
<desc id="desc">Editorial theme {safe_topic} and featured project {safe_project}; no live performance claims.</desc>
<defs><linearGradient id="bg"><stop stop-color="#071628"/><stop offset="1" stop-color="#201840"/></linearGradient><linearGradient id="line"><stop stop-color="#28D9E9"/><stop offset="1" stop-color="#A78BFA"/></linearGradient></defs>
<rect width="1200" height="174" rx="19" fill="url(#bg)"/>
<rect x="20" y="19" width="7" height="136" rx="3" fill="url(#line)"/>
<g font-family="Arial,Helvetica,sans-serif">
<text x="50" y="46" fill="#6CE9F5" font-size="13" font-weight="700" letter-spacing="2">STUDIO SIGNAL  /  {day.isoformat()} UTC</text>
<text x="50" y="94" fill="#F6F8FF" font-size="32" font-weight="800">{safe_topic}</text>
<text x="51" y="125" fill="#C2D0E3" font-size="17">{safe_caption}</text>
<text x="715" y="47" fill="#AC9EFC" font-size="13" font-weight="700" letter-spacing="2">FEATURED PROJECT / ROTATING SPOTLIGHT</text>
<text x="715" y="93" fill="#FAFAFF" font-size="26" font-weight="800">{safe_project}</text>
<text x="715" y="122" fill="#BFCBE5" font-size="15">{detail}</text>
<text x="51" y="152" fill="#6D89AD" font-size="11">Editorial rotation • Not latest news, live results, or a shipping claim</text>
</g>
<path d="M683 34V139" stroke="#42547A" stroke-width="1"/>
</svg>
'''

def main():
    today = datetime.now(timezone.utc).date()
    target = ROOT / "assets" / "daily-focus.svg"
    target.write_text(render(today), encoding="utf-8")

if __name__ == "__main__":
    main()
