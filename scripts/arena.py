"""Generate public-only dashboard from anonymous GitHub REST endpoints."""
import json
import urllib.request
import urllib.parse
from pathlib import Path
from xml.sax.saxutils import escape
OWNER = "dapperdude404"
ROOT = Path(__file__).resolve().parents[1]
def api(path):
    req = urllib.request.Request("https://api.github.com" + path, headers={"User-Agent":"arena-public-dashboard","Accept":"application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=25) as response:
        return json.load(response)
def public_only(rows):
    return [r for r in rows if r.get("private") is False and r.get("visibility") == "public" and r.get("owner",{}).get("login","").lower()==OWNER]
def collect():
    rows=[]
    for page in range(1, 21):
        batch=api(f"/users/{OWNER}/repos?type=owner&per_page=100&page={page}")
        rows.extend(public_only(batch))
        if len(batch)<100: break
    return rows
def render(rows, releases):
    lines=["# Public repository dashboard","","Generated from anonymous public GitHub API data.","","| Repository | Language | Stars | Latest published release |","|---|---|---:|---|"]
    for r in sorted(public_only(rows),key=lambda x:x["name"].lower()):
        name=r["name"]
        if not all(c.isalnum() or c in "._-" for c in name): continue
        lang=str(r.get("language") or "—").replace("|","").replace("\n"," ")
        tag=str(releases.get(name,"—")).replace("|","").replace("\n"," ").replace("<","&lt;").replace(">","&gt;").replace("[","").replace("]","")
        lines.append(f"| [{name}](https://github.com/{OWNER}/{name}) | {lang} | {int(r.get('stargazers_count',0))} | {tag} |")
    return "\n".join(lines)+"\n"
def activity_svg(events):
    # Public event counts, not the private contribution calendar.
    counts={}
    for event in events:
        if event.get("public") is True and event.get("type")=="PushEvent":
            day=event.get("created_at","")[:10]
            if len(day)==10: counts[day]=counts.get(day,0)+1
    bars=[]
    for i,(day,n) in enumerate(sorted(counts.items())[-30:]):
        h=min(80,n*10)
        bars.append(f'<rect x="{20+i*25}" y="{110-h}" width="18" height="{h}" fill="#64e4df"><title>{escape(day)}: {n} public push events</title><animate attributeName="opacity" values=".65;1;.65" dur="3s" repeatCount="indefinite" begin="{i/10}s"/></rect>')
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 140"><rect width="800" height="140" rx="12" fill="#101827"/><text x="20" y="22" fill="white" font-family="monospace" font-size="14">Recent public push activity (API sample)</text>'+''.join(bars)+'</svg>'
def main():
    rows=collect()
    releases={}
    import urllib.error
    for r in rows[:35]:
        try:
            rel=api(f"/repos/{OWNER}/{urllib.parse.quote(r['name'],safe='')}/releases/latest")
            if not rel.get("draft") and not rel.get("prerelease"): releases[r["name"]]=rel.get("tag_name","—")
        except urllib.error.HTTPError as e:
            if e.code!=404: raise
    events=api(f"/users/{OWNER}/events/public?per_page=100")
    (ROOT/"PUBLIC_DASHBOARD.md").write_text(render(rows,releases),encoding="utf-8")
    (ROOT/"assets/public-activity.svg").write_text(activity_svg(events),encoding="utf-8")
if __name__=="__main__": main()
