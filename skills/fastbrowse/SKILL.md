---
name: fastbrowse
description: Schneller Chromium-Lauf per Python/Playwright – eine Befehlszeile statt vieler Browser-MCP-Klicks. Nutzen bei jedem Web-Task mit Chromium/Browser (Seite lesen, klicken, ausfüllen, Screenshot, Links, JS auswerten), BEVOR Browser-MCP-Tools einzeln aufgerufen werden.
---
**Wahl des Werkzeugs (immer ohne Screenshots arbeiten, Text/Snapshot reicht):**
- Seite unbekannt → `playwright-cli` (Session bleibt offen, Text-Snapshot mit Refs): `playwright-cli open URL --browser=chrome --headed` → Snapshot-YAML lesen → `playwright-cli click e15` / `fill e5 "x" --submit` → `close`. Selektoren auch als `"getByRole('button',{name:'X'})"`. Login behalten: `open --persistent`.
- Ablauf/Selektoren bekannt oder wiederholt → `fb.py` (Batch, unten).
- Screenshot nur wenn Layout/Optik geprüft werden muss.

Standard-Weg für Browser-Aufgaben: **ein Aufruf, mehrere Aktionen** statt Klick-für-Klick über MCP.

```bash
~/.venvs/fastbrowse/bin/python ~/.claude/skills/fastbrowse/fb.py URL aktion1 aktion2 ...
```
Aktionen: `text[:SEL]` `html[:SEL]` `shot[:PFAD]` `shotfull[:PFAD]` `click:SEL` `fill:SEL=WERT` `press:KEY` `wait:SEL` `goto:URL` `eval:JS` `links` `title` `url`
Läuft immer im echten Google Chrome, sichtbar. Flags: `--images` (Bilder laden), `--profile` (Login bleibt, ~/.fastbrowse-profile), `--headless` (unsichtbar), `--timeout MS`.

Beispiel: `fb.py example.com fill:'#q=test' press:Enter wait:.results text:.results shot`

- Selektoren zuerst per `html`/`links` erkunden, dann alles in EINEN Lauf packen.
- Bilder/Fonts standardmäßig geblockt → schneller; für Screenshots/Layout `--images`.
- **Eingebauter Claude-Browser (`mcp__Claude_Browser__*`) ist per Hook gesperrt** – nie versuchen. Immer echter Chrome auf dem Laptop.
- Browser-MCP (Claude in Chrome) nur noch wenn echte Nutzer-Sitzung/Logins im echten Chrome nötig oder lokaler Dev-Server-Preview.
- Setup auf neuem Rechner: `python3 -m venv ~/.venvs/fastbrowse && ~/.venvs/fastbrowse/bin/pip install playwright` (Chromium-Cache ~/Library/Caches/ms-playwright vorhanden, sonst `~/.venvs/fastbrowse/bin/playwright install chromium`).
