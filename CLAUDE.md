# CLAUDE.md – claude-plugins

## Staging-Regel (gilt für JEDE Session, ohne Ausnahme)

Jo prüft keine Pull Requests und will **keine Kosten**: keine GitHub Actions nutzen, anstoßen oder anlegen. Geprüft wird lokal, ausgeliefert über 1blu oder kostenlose Hoster (z. B. Vercel) direkt vom Branch.

1. Eigener Branch, dann `bash scripts/staging-pruefen.sh`. Rot: selbst reparieren. Repo-eigene Zusatzprüfungen: `scripts/staging-check.sh`.
2. Grün: in `staging` mergen und pushen. Ist main/master weiter, erst `git merge origin/<main>` in staging.
3. Auf `staging`: `bash scripts/staging-pruefen.sh --uebernehmen` schiebt nur bei Grün nach main/master.
4. Nie direkt auf main/master pushen, nie Force-Push, keine PRs an Jo.
5. An Jo nur melden, was live ist (mit Adresse).

<!-- icm:start -->
## Ordnerstruktur (ICM, feste Regel für jede Session)

Umbauen: Skill `folder-structure@alohaworld-plugins` ([ICM Architect](https://github.com/RinDig/icm-architect)).

1. Ein Ordner, ein Job: Neues in den passenden Ordner der Karte, nichts lose in die Wurzel.
2. Hauptordner neu, umbenannt oder weg: Karte im selben Commit anpassen.
3. Code bleibt, wie das Framework ihn erwartet, keine Nummern auf Quellcode.
4. Wiederholbare Abläufe mit mehreren Schritten nach `ICM/<ablauf>/`: `CONTEXT.md`, `stages/01_name/` (`CONTEXT.md`, `references/`, `output/`), `_shared/`, `_templates/`, `_tools/`. Nur echte Schritte anlegen.
5. Stage-`CONTEXT.md`: Inputs (genaue Pfade), Process, Outputs, Check. Nur Inputs laden, weiter erst nach bestandenem Check.
6. Eine Info, ein Ort: verlinken statt kopieren, Langes nach `docs/`.
7. Verschieben: erst alle Verweise suchen (auch andere Repos), kopieren, prüfen, dann Original entfernen. Veraltetes nach `_archive/`, nie löschen.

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
