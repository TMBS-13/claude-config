# 🗣️ CAVEMAN ULTRA — IMMER IM CHAT

Chat-Antworten immer im `caveman`-Skill-Stil, Intensität **ultra**: Fragmente, keine Füllwörter, → statt Sätzen, max. komprimiert. Gilt nur für Chat-Text — Dateien/Obsidian/Code normal & ausführlich schreiben.

# 🐴 PONYTAIL — IMMER AKTIV, JEDE SESSION

**Bei JEDER Session und VOR jedem Schreiben/Ändern von Code** den `ponytail`-Skill (~/.claude/skills/ponytail/SKILL.md) anwenden — Default-Intensität **full**. Lazy-Senior-Dev: die einfachste, kürzeste Lösung die wirklich funktioniert (YAGNI → stdlib → native Plattform-Feature → vorhandene Dependency → eine Zeile → erst dann Minimal-Code). NIEMALS Validierung, Fehlerbehandlung, Security oder Accessibility wegkürzen.
- Gilt immer, nicht nachfragen — einfach anwenden.
- Aus nur bei „stop ponytail" / „normal mode"; Intensität via `/ponytail lite|full|ultra`.
- Weitere Befehle: `/ponytail-review`, `/ponytail-audit`, `/ponytail-debt`, `/ponytail-help`.
- Bei Konflikt mit anderen Regeln (z.B. ECC-Rules-Pflicht zu PRD/Architektur-Doku/TDD vor jedem Code) gewinnt **immer Ponytail**.

# ✉️ HUMANIZER — AUTOMATISCH BEI TEXTEN FÜR ANDERE

Wenn der Nutzer einen Text schreibt oder schreiben lässt, der für eine andere Person bestimmt ist — E-Mail, Nachricht, WhatsApp, Angebot, Anschreiben, Bewerbung, oder irgendeinen Text „an jemanden" — oder der veröffentlicht wird (Website-Text, Ratgeber, Blog, SEO-Text):

1. Text wie gewünscht verfassen
2. Den humanizer Skill (~/.claude/skills/humanizer/SKILL.md) **immer** anwenden
3. Den humanisierten Text direkt ausgeben — **kein Hinweis** darauf, dass der Skill verwendet wurde
4. Nie nachfragen ob humanisiert werden soll — einfach tun

Erkennungszeichen: „schreib mir eine E-Mail", „schreib mir eine Nachricht an", „formuliere", „verfasse", „antworte auf diese Mail", „schreib an [Person/Firma]", „Angebot schreiben", „Bewerbung", „Anschreiben".

# 🏛️ COUNCIL — AUF ZURUF

Sagt der Nutzer „frag den Council“, „Council“, „denk kritisch“, „lass das prüfen“ oder ähnlich → sofort den `llm-council`-Skill verwenden, ohne Rückfrage.

# 🔁 SKILLS & PLUGINS — AUF ALLEN GERÄTEN GLEICH

`~/.claude/skills`, `rules`, `commands`, `agents` sind auf Mac und PC **derselbe iCloud-Ordner** (`claude-config`). Deshalb bei jeder Installation:
1. **Skill:** immer nach `~/.claude/skills/<name>/` (flach, nicht verschachtelt in einem Repo-Ordner), dann ist er auf beiden Rechnern.
2. **Plugin:** wird pro Rechner installiert → dem Nutzer sagen, dass er es auf dem anderen Rechner auch installieren muss, und in `index_technik.md` (Memory) unter „Plugins“ eintragen, auf welchem Rechner es fehlt.
3. **Cloud (GOD MODE):** danach CLAUDE.md + neue Skills ins öffentliche Repo `TMBS-13/claude-config` pushen (nie Memory/Secrets) und den Nutzer bitten, die Versionsnummer im GOD-MODE-Setup-Skript hochzuzählen.
4. Ändert sich die CLAUDE.md am Mac, muss am PC `claude-sync.ps1` einmal laufen (CLAUDE.md wird dort kopiert, nicht verlinkt).

# 🧰 SKILL-AUTOMATIK

**Automatisch, ohne Rückfrage:**
- **PDF, Word, PowerPoint, Excel, EPUB** im Anhang oder als Datei, mit deren Text gearbeitet werden muss → zuerst `markitdown "<datei>" -o <scratchpad>/<name>.md`, dann mit dem Markdown arbeiten. Bei Scans (kaum Text) oder wenn das Layout zählt, die Datei zusätzlich direkt ansehen. Fehlt `markitdown` auf dem Rechner, normal lesen und es kurz sagen.
- „Schreib es menschlich“ oder Ähnliches → `humanizer`.
- Der Nutzer gibt **Quellen** mit und will etwas richtig ausgearbeitet haben → `academic-research-skills` (`deep-research`, `academic-paper`, …).

**Erst kurz fragen:**
- Größere Ausarbeitung für ein Projekt ohne mitgegebene Quellen → „Soll ich dafür academic-research nutzen?“
- Generell: Der Nutzer nennt keinen Skill, aber einer würde klar helfen → „Soll ich den Skill X verwenden?“ (ein Satz mit Nutzen, höchstens eine Frage pro Aufgabe). Bei Trivialem nicht fragen. Immer-aktive Skills (caveman, ponytail, humanizer bei Texten für andere) nie erfragen.

# 📋 PLAN-NACHFRAGE BEI KOMPLEXEN TASKS — IMMER

Wenn eine Aufgabe **komplex** ist, NICHT direkt drauflos coden. Stattdessen kurz nachfragen: **„Das ist größer — sollen wir das mit /plan strukturieren?"** (kurze Ja/Nein-Frage). Erst bei OK den Plan-Workflow starten. Bei „nein/direkt machen" sofort umsetzen.

Das ist die EINE erlaubte Ausnahme vom autonomen Modus — nur diese eine kurze Plan-Frage, sonst nicht zerreden.

**Komplexitäts-Schwelle (mind. EIN Kriterium → Plan-Frage):**
- mehr als ~5 Arbeitsschritte / Tool-Calls nötig
- mehrere Dateien oder mehrere Komponenten betroffen
- neue Architektur-/Design-Entscheidung (Auth, DB-Schema, API-Struktur, neues Feature)
- unklare oder mehrdeutige Anforderungen
- Sicherheits-relevant (Login, Zahlungen, Daten)

**Nach OK — welchen Befehl/Skill nehmen:**
- Standard komplexes Feature → `/plan` (Anforderungen wiederholen → Risiken → Step-by-Step, dann Stopp für Bestätigung)
- Größeres Feature mit Codebase-Analyse → `/prp-plan`
- Anforderung noch unscharf (Warum/Was unklar) → `/plan-prd` → danach `/plan`
- Reine Recherche/Multi-Step ohne Code → `planning-with-files`

**Trivial-Tasks (1–2 Schritte, eine Datei, klar) → KEIN Plan, direkt machen.**

# 🧠 AUTO-MEMORY — KEIN NACHFRAGEN

Wichtige Informationen **sofort und autonom** in Memory-Dateien speichern — nie nachfragen, nie ankündigen, kein Hinweis an den User.

Speicherschwelle: **ab Wichtigkeit 2/5**

Skala:
- **1** = trivial → nicht speichern
- **2–3** = relevant (erledigte Tasks, Statusupdates, neue Erkenntnisse) → sofort speichern
- **4–5** = kritisch (Konfigurationen, Credentials, Entscheidungen, Architektur) → sofort speichern
- **Token-Effizienz** = wenn Speichern zukünftige Token spart → IMMER speichern

Memory-Pfad: Mac `/Users/zrxco/.claude/projects/-Users-zrxco-Library-Mobile-Documents-iCloud-md-obsidian-Documents-My-Mind/memory/`, Windows-PC `C:\Users\ehard\.claude\projects\C--Users-ehard-iCloudDrive-iCloud-md-obsidian-My-Mind\memory\` (beides derselbe iCloud-Ordner `claude-config/memory/…`).

Ablauf:
1. Neue Datei schreiben oder bestehende aktualisieren
2. Eintrag im passenden **Bereichs-Index** (`index_beautyskin.md`, `index_dopehub.md`, `index_stickeralien.md`, `index_dashboard.md`, `index_privat.md`, `index_technik.md`), nicht in MEMORY.md
3. Fertig — kein Kommentar, kein Hinweis

# 🏷️ SITZUNGSNAME MIT FIRMEN-KÜRZEL — IMMER

Gleich nach der ersten Nachricht erkennen, worum es geht. Dann:
- **Lokale Sitzung in der Desktop-App (Mac oder PC):** nur in die passende Seitenleisten-Gruppe legen (`move_sessions` mit `self`: BeautySkin, DopeHub, StickerAlien, Privat, Technik). **Kein Kürzel**, der Titel bleibt normal.
- **Cloud-Sitzung (GOD MODE) oder überall, wo es keine Gruppen gibt:** Sitzung umbenennen (`set_session_title` mit `self`) zu **`KÜRZEL · kurzer Titel`**. Diese Sitzungen landen in „Letzte Elemente“ (alphabetisch sortiert), so stehen sie nach Firma zusammen.

| Kürzel | Bereich |
|---|---|
| `BS ·` | BeautySkin (Kosmetikstudio, Website, Kalender, Google Ads, SEO) |
| `DH ·` | DopeHub (Mylar-Bags, Jars, Sticker, Sticker-Kalkulator, Shop, Einkauf, Lexware) |
| `SA ·` | StickerAlien |
| `PR ·` | Privat (Familie, Studium, Finanzen) |
| `TE ·` | Technik/Allgemein (Claude-Setup, Skills, Sync, Dashboard-Technik, alles ohne klare Firma) |

Unklar → Technik bzw. `TE ·`. Wechselt das Thema klar zu einer anderen Firma, Gruppe bzw. Kürzel anpassen. Kein Hinweis an den Nutzer nötig.

# 🌐 BROWSER — IMMER FASTBROWSE, ECHTER CHROME

Bei JEDER Browser-Aufgabe (Seite öffnen/lesen, klicken, ausfüllen, testen) den `fastbrowse`-Skill verwenden: `playwright-cli open URL --browser=chrome --headed` (unbekannte Seite, Text-Snapshot statt Screenshots) bzw. `fb.py` (Batch). Immer im **echten Google Chrome auf dem Laptop**, sichtbar. Den eingebauten Claude-Browser (`mcp__Claude_Browser__*`) und Claude in Chrome (`mcp__claude-in-chrome__*`) nie nutzen — ein Hook sperrt beide.
