# Skill personali per Claude Code

Copia di riserva delle skill personali create nelle sessioni cloud, dove `~/.claude` è temporaneo.

| Cartella / file | Cosa contiene |
|---|---|
| `impara-da-video/` | Comando `/impara-da-video`: studia un video (YouTube o file) con Watch e ne ricava una skill operativa |
| `setup-watch.sh` | Installa Watch v0.3.2 (bradautomates/claude-video) con yt-dlp e Deno, motore locale e solo sottotitoli. È lo stesso script salvato come setup script dell'ambiente cloud «Default» |

## Ripristino

- **Claude Code (computer o sessione cloud):** `cp -r claude-skills/impara-da-video ~/.claude/skills/`
  e, se manca Watch, `bash claude-skills/setup-watch.sh` (nelle sessioni cloud) oppure, in Claude Code
  sul computer, `claude plugin marketplace add bradautomates/claude-video` e
  `claude plugin install watch@claude-video`.
- **claude.ai (tutte le sessioni):** zip della cartella `impara-da-video` (la cartella al primo
  livello dello zip), poi Customize › Skills › + › Create skill › Upload a skill, e attivarla.

## Rete necessaria nelle sessioni cloud

Domini consentiti: `www.youtube.com`, `youtube.com`, `m.youtube.com`, `youtubei.googleapis.com`
(già nell'ambiente «Default») e `*.googlevideo.com` (flussi video, serve per i fotogrammi: si
aggiunge a mano nelle impostazioni dell'ambiente, perché è un carattere jolly).
