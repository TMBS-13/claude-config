#!/usr/bin/env python3
"""fb.py – schneller Chromium-Lauf: EIN Start, viele Aktionen, ein Output.

  fb.py URL [aktion ...] [--images] [--profile] [--headless] [--timeout MS]

Aktionen (in Reihenfolge):
  text[:SEL]        sichtbarer Text (Default body)
  html[:SEL]        outerHTML
  shot[:PFAD]       Screenshot (Default /tmp/fb.png), shotfull[:PFAD] = ganze Seite
  click:SEL         klicken
  fill:SEL=WERT     Feld füllen
  press:TASTE       z.B. press:Enter
  wait:SEL          auf Element warten
  goto:URL          weiter navigieren
  eval:JS           JS-Ausdruck, Ergebnis als JSON
  links             alle Links (Text -> href)
  title / url       Titel / aktuelle URL
Standard: Bilder/Fonts/Media blockiert (schneller). --images = alles laden.
Läuft im echten Google Chrome, sichtbar (--headless = unsichtbar).
--profile = persistentes Login-Profil (~/.fastbrowse-profile).
"""
import json, sys, os
from playwright.sync_api import sync_playwright

BLOCK = {"image", "font", "media"}

def run(url, acts, images, profile, headless, timeout):
    with sync_playwright() as p:
        kw = dict(headless=headless, channel="chrome", viewport={"width": 1280, "height": 800})
        if profile:
            ctx = p.chromium.launch_persistent_context(os.path.expanduser("~/.fastbrowse-profile"), **kw)
        else:
            ctx = p.chromium.launch(headless=headless, channel="chrome").new_context(viewport=kw["viewport"])
        ctx.set_default_timeout(timeout)
        if not images:
            ctx.route("**/*", lambda r: r.abort() if r.request.resource_type in BLOCK else r.continue_())
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto(url, wait_until="domcontentloaded")
        for a in acts:
            k, _, v = a.partition(":")
            if k == "text": print(page.inner_text(v or "body"))
            elif k == "html": print(page.locator(v or "html").first.evaluate("e=>e.outerHTML"))
            elif k in ("shot", "shotfull"):
                f = v or "/tmp/fb.png"; page.screenshot(path=f, full_page=k == "shotfull"); print("shot:", f)
            elif k == "click": page.click(v)
            elif k == "fill": s, _, val = v.partition("="); page.fill(s, val)
            elif k == "press": page.keyboard.press(v)
            elif k == "wait": page.wait_for_selector(v)
            elif k == "goto": page.goto(v, wait_until="domcontentloaded")
            elif k == "eval": print(json.dumps(page.evaluate(v), ensure_ascii=False))
            elif k == "links":
                for t, h in page.eval_on_selector_all("a[href]", "a=>a.map(x=>[x.innerText.trim().slice(0,60),x.href])"): print(f"{t} -> {h}")
            elif k == "title": print(page.title())
            elif k == "url": print(page.url)
            else: sys.exit(f"unbekannte Aktion: {a}")
        ctx.close()

if __name__ == "__main__":
    a = sys.argv[1:]
    flags = {"--images", "--profile", "--headless"}
    f = {x for x in a if x in flags}
    a = [x for x in a if x not in flags]
    t = 15000
    if "--timeout" in a:
        i = a.index("--timeout"); t = int(a[i + 1]); del a[i:i + 2]
    if not a: sys.exit(__doc__)
    url = a[0] if "://" in a[0] else "https://" + a[0]
    run(url, a[1:] or ["text"], "--images" in f, "--profile" in f, "--headless" in f, t)
