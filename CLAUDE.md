# CLAUDE.md – claude-plugins

## Staging-Regel (gilt für JEDE Session, ohne Ausnahme)

Jo prüft keine Pull Requests und will **keine Kosten**: keine GitHub Actions benutzen oder anlegen (Minuten kosten Geld). Geprüft wird lokal, ausgeliefert wird über 1blu bzw. die kostenlosen Hoster (z. B. Vercel), die direkt vom Branch bauen.

1. Auf einem eigenen Branch arbeiten. Prüfen: `bash scripts/staging-pruefen.sh` (baut, testet, lädt alle Seiten). Bei Rot selbst reparieren.
2. Grün: in `staging` mergen und `staging` pushen. Ist main/master weiter als staging, erst `git merge origin/<main>` in staging.
3. Auf `staging` erneut: `bash scripts/staging-pruefen.sh --uebernehmen`. Nur bei Grün schiebt das Skript `staging` nach main/master (nur vorwärts, nie Force-Push).
4. Nie direkt auf main/master pushen, keine PRs zur Prüfung an Jo, keine Workflows unter `.github/workflows/` anstoßen oder neu anlegen.
5. Repo-eigene Zusatzprüfungen gehören in `scripts/staging-check.sh` (das Prüfskript führt sie mit aus).
6. An Jo nur melden, was live ist (mit Adresse), nicht was zu prüfen wäre.

<!-- icm:start -->
## Ordnerstruktur (ICM, feste Regel für jede Session)

Methode: [ICM Architect](https://github.com/RinDig/icm-architect) (Jake Van Clief). Zum Umbauen den Skill `folder-structure@alohaworld-plugins` nutzen.

1. **Ein Ordner, ein Job.** Neue Datei kommt in den passenden Ordner der Karte unten. Nichts lose in die Wurzel legen.
2. **Kein neuer Hauptordner ohne Zeile in der Karte.** Ordner umbenannt, neu oder weg: Karte im selben Commit anpassen.
3. **Code bleibt, wie das Framework ihn erwartet** (`src/`, `app/`, `api/`, `tests/` usw.). Keine Nummern auf Quellcode.
4. **Wiederholbarer Ablauf mit mehreren Schritten** (Recherche, Text, Produktion usw.) kommt nach `ICM/<ablauf>/`:
   `CONTEXT.md` (Ablauf auf einen Blick), `stages/01_name/` mit `CONTEXT.md`, `references/`, `output/`, dazu `_shared/` (feste Regeln), `_templates/`, `_tools/`. Nur Schritte anlegen, die es wirklich gibt.
5. **Jede Stage-`CONTEXT.md` hat vier Teile:** Inputs (genaue Pfade), Process, Outputs, Check. Weiter geht es erst, wenn der Check bestanden ist. Nur laden, was unter Inputs steht.
6. **Eine Info, ein Ort.** Verlinken statt kopieren. Langes gehört nach `docs/`, nicht in diese Datei.
7. **Verschieben:** erst alle Verweise suchen (Code, Skripte, Configs, andere Repos), kopieren, prüfen, dann das Original entfernen. Veraltetes nach `_archive/`, nie löschen.

### Karte

| Pfad | Inhalt |
|---|---|
| `.claude-plugin/marketplace.json` | Liste aller Plugins |
| `plugins/<name>/` | ein Plugin je Ordner: `.claude-plugin/plugin.json`, `skills/`, `README.md` |
| `setup/` | Hooks fürs Always-on-Profil |
| `scripts/` | Staging-Prüfung |
| `docs/` | Notizen |

Neues Plugin: Ordner unter `plugins/` und Eintrag in `marketplace.json` im selben Commit.
<!-- icm:end -->
