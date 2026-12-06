"""Build the GitBook site-redirect CSV for docs.ui-color-palette.com.

Candidates: every markdown path ever committed (mapped to its possible public
URLs) plus the docs URLs seen in Search Console. Each candidate that returns
404 today gets the closest live page as destination.
"""
import csv
import glob
import os
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

HOST = "https://docs.ui-color-palette.com"
here = sys.argv[1]
live = {l.strip() for l in open(f"{here}/live.txt") if l.strip()}
live.add("/")
PLATS = ("figma", "framer", "penpot", "sketch")

GSC = """/claude /guides/export-a-color-palette-to-code /guides/create-a-color-palette /sketch /glossary
/guides/manage-a-color-palette /framer/guides/generate-a-color-palette-documentation /mcp /claude/skills
/penpot/shared-documentation /framer /others/release-notes/ui-color-palette-21 /introduction/what-is-the-lch-model
/guides/sync-a-color-palette-to-the-local-library /guides/master-a-color-palette /guides/generate-a-color-palette-documentation
/others/release-notes/ui-color-palette-29 /framer/guides/create-a-color-palette /introduction/plugin-capabilities-on-figma-products
/penpot/introduction/palette-publication-lifecycle /user-management/update-your-preferences /others/release-notes/ui-color-palette-26
/user-management/plans /others/release-notes/ui-color-palette-22 /framer/user-management /others/release-notes/ui-color-palette-20
/guides/publish-and-synchronize-a-color-palette /others/release-notes/ui-color-palette-23 /introduction/palette-publication-lifecycle
/introduction/how-ui-color-palette-on-figma-works /penpot/guides/create-a-color-palette-1 /legal/terms-of-sale
/user-management/manage-your-license-one /framer/guides/master-a-color-palette /sketch/user-management/update-your-preferences
/others/release-notes/ui-color-palette-32 /others/release-notes /introduction/the-difference-between-one-and-team
/framer/guides/publish-and-synchronize-a-color-palette /others/ui-color-palette-5-millesime-migration-process
/others/release-notes/ui-color-palette-19 /introduction/fees-from-the-credit-system /framer/guides/sync-a-color-palette-to-the-local-library
/penpot/introduction/how-ui-color-palette-on-penpot-works /legal/privacy-policy /claude/platforms /others/release-notes/ui-color-palette-28
/framer/guides/export-a-color-palette-to-code /figma/guides/manage-a-color-palette /introduction/free-and-pro
/sketch/guides/master-a-color-palette /penpot/guides/sync-a-color-palette-to-the-local-library /figma/introduction/free-and-pro
/figma/others/release-notes/ui-color-palette-21 /general/user-management/manage-your-license /others/release-notes/ui-color-palette-31
/introduction/platform-capabilities /figma/others/release-notes/ui-color-palette-23 /figma/guides/simulate-a-color-palette-on-a-selection
/figma/others/release-notes/ui-color-palette-32 /figma/others/release-notes /others/release-notes/ui-color-palette-30 /claude/agents
/figma/others/ui-color-palette-5-millesime-migration-process /framer/introduction/free-and-pro /figma/others/release-notes/ui-color-palette-19
/penpot/guides/simulate-a-color-palette-on-a-selection /framer/shared-documentation /figma/shared-documentation /framer/glossary
/sketch/shared-documentation /figma/user-management/manage-your-license-team /figma/user-management/update-your-preferences
/figma/others/release-notes/ui-color-palette-22""".split()


def urls_for(path):
    """Public URLs a repo markdown path may have been served at."""
    p = re.sub(r"(/README)?\.md$", "", path)
    p = "" if p == "README" else p
    parts = p.split("/", 1)
    head, rest = parts[0], (parts[1] if len(parts) > 1 else "")
    if head == "redirects":  # this tooling folder, never published
        return []
    if head in ("general",):
        return ["/" + rest]
    if head == "figma":  # Figma was the root space before 2026-09-21
        return ["/figma/" + rest if rest else "/figma", "/" + rest]
    if head in PLATS + ("claude", "mcp", "api", "legal"):
        return ["/" + p]
    return ["/" + p]  # figma-era root paths


cands = set(GSC)
for line in open(f"{here}/allpaths.txt"):
    for u in urls_for(line.strip()):
        cands.add(u.rstrip("/") or "/")
cands = {c for c in cands if "#" not in c}

SECTION = {
    "create-a-color-palette": "/guides/create-a-color-palette",
    "manage-a-color-palette": "/guides/manage-a-color-palette",
    "master-a-color-palette": "/guides/master-a-color-palette",
    "transfer-a-color-palette": "/guides/export-a-color-palette-to-code",
    "export-a-color-palette": "/guides/export-a-color-palette-to-code",
    "publish-a-color-palette": "/guides/publish-and-synchronize-a-color-palette",
    "sync-a-color-palette": "/guides/sync-a-color-palette-to-the-local-library",
    "generate-a-color-palette-documentation": "/guides/generate-a-color-palette-documentation",
    "edit-a-color-palette": "/guides/manage-a-color-palette",
    "deploy-a-color-palette": "/guides/export-a-color-palette-to-code",
}
EXACT = {
    "/deploy-a-color-palette/turn-the-palette-into-local-styles": "/figma/guides/sync-a-color-palette-to-the-local-library",
    "/publish-and-transfer-a-color-palette/export-the-palette": "/guides/export-a-color-palette-to-code",
    "/publish-and-transfer-a-color-palette/overview": "/guides/publish-and-synchronize-a-color-palette",
    "/publish-and-transfer-a-color-palette/sync-the-palette-to-the-local-styles": "/figma/guides/sync-a-color-palette-to-the-local-library",
    "/publish-and-transfer-a-color-palette/sync-the-palette-to-the-local-variables-pro": "/figma/guides/sync-a-color-palette-to-the-local-library",
    "/manage-a-color-palette/update-your-preferences": "/user-management/update-your-preferences",
    "/user-management/manage-your-license-team": "/figma/user-management/manage-your-license-team",
    "/legal/cookie-policy": "/legal/cookies-policy",
    "/penpot/legal/terms-of-sales": "/legal/terms-of-sale",
    "/troubleshooting": "/figma",
    "/others/troubleshooting": "/figma",
    "/claude/changelog": "/claude",
}


def first_live(*opts):
    for o in opts:
        if o in live:
            return o
    return None


def target(src):
    if src in EXACT:
        return EXACT[src]
    m = re.match(r"^/(figma|framer|penpot|sketch)(/.*)?$", src)
    plat, r = (m.group(1), m.group(2) or "") if m else (None, src)
    r = re.sub(r"-1$", "", r)
    if r.startswith("/general/"):
        r = r[len("/general"):]
    pp = f"/{plat}" if plat else "/figma"

    rn = re.match(r"^(?:/others)?/release-notes(?:/(ui-color-palette-\d+))?$", r)
    if rn:
        return first_live(f"/figma/others/release-notes/{rn.group(1)}", "/figma/others/release-notes")
    if re.match(r"^(?:/others)?/legal(/.*)?$", r):
        leaf = r.rsplit("/", 1)[-1]
        return first_live(f"/legal/{leaf}", "/legal")
    if r.endswith("glossary"):
        return "/glossary"
    if re.search(r"fees-from-the-credit-system|difference-between-one-and-(?:team|figma)|/plans$", r):
        return "/user-management/plans"
    if re.search(r"manage-your-license", r):
        return "/user-management/manage-your-license"
    if "what-is-the-lch-model" in r:
        return "/introduction/what-is-the-lch-model"
    hw = re.search(r"how-ui-color-palette-on-(\w+)-works", r)
    if hw:
        return first_live(f"/{hw.group(1)}/introduction/how-ui-color-palette-on-{hw.group(1)}-works")

    t = first_live(pp + r, r)
    if t:
        return t
    head = r.strip("/").split("/")[0]
    if head == "sync-a-color-palette":
        return "/figma/guides/sync-a-color-palette-to-the-local-library"
    if head in SECTION:
        return SECTION[head]
    if r == "/others" or r.startswith("/others/"):
        return first_live("/figma" + r, "/figma/others/release-notes")
    if plat and r in ("/user-management", "/guides", "/introduction", "/legal"):
        return f"/{plat}"
    return None


def status(u):
    req = urllib.request.Request(
        HOST + u, headers={"User-Agent": "curl/8.7.1", "Accept": "*/*"}
    )
    opener = urllib.request.build_opener(NoRedirect)
    try:
        return opener.open(req, timeout=20).status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return 0


def status_retry(u):
    import time
    for i in range(4):
        c = status(u)
        if c:
            return c
        time.sleep(2 * (i + 1))
    return 0


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def in_space_sources():
    """Old URLs already redirected by a space's .gitbook.yaml."""
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out = set()
    for f in glob.glob(f"{root}/*/.gitbook.yaml"):
        space = os.path.basename(os.path.dirname(f))
        base = "" if space == "general" else "/" + space
        block = False
        for l in open(f):
            if l.strip() and not l.startswith(" "):
                block = l.startswith("redirects:")
            elif block and ":" in l:
                out.add(f"{base}/{l.split(':', 1)[0].strip()}")
    return out


IN_SPACE = in_space_sources()
todo = sorted(c for c in cands if c not in live)
with ThreadPoolExecutor(3) as ex:
    st = dict(zip(todo, ex.map(status_retry, todo)))

rows, unresolved, other = [], [], []
for s in todo:
    code = st[s]
    if code == 404 or (300 <= code < 400 and s in IN_SPACE):
        t = target(s)
        (rows if t else unresolved).append((s, t))
    elif code not in (200,):
        other.append((s, code))

with open(f"{here}/site-redirects.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["source", "destination", "intent"])
    for s, t in rows:
        w.writerow([s, HOST + t, "live"])

print(f"candidates={len(cands)} not-in-sitemap={len(todo)} redirects={len(rows)}")
print("UNRESOLVED:", *unresolved, sep="\n  ")
print("NON-404 NON-200:", *other, sep="\n  ")
