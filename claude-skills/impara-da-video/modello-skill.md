# Modello per la skill appresa

Copia lo scheletro qui sotto in `<cartella>/<nome>/SKILL.md` e sostituisci ogni `{{…}}`.
Togli le sezioni facoltative vuote; non lasciare segnaposto (`controlla_skill.py` li segnala).
Citazioni temporali: `[mm:ss](https://www.youtube.com/watch?v=ID&t=SECONDIs)`; con più video
`[V1 mm:ss](…)`, `[V2 mm:ss](…)`; per un file locale `[mm:ss]` + nome del file in «Fonti».
Nomi di comandi, pulsanti, menu e parametri: **nella lingua originale**, tra `backtick`.

````markdown
---
name: {{verbo-oggetto, kebab-case, = nome della cartella}}
description: {{Cosa fa + quando usarla, in terza persona, max 200 caratteri. Es.: "Monta un reel verticale da girato grezzo con tagli sul ritmo e sottotitoli. Usare per «fammi un reel», «taglia per Instagram»."}}
---

# {{Titolo: l'azione, non il titolo del video}}

> Appresa da [{{titolo del video}}]({{link}}) di {{autore/canale}} ({{durata}}, lingua originale: {{lingua}}).
> Studiata il {{AAAA-MM-GG}} con `/impara-da-video`. Competenza: {{una frase}}.

## Quando usarla
- {{situazioni e frasi tipiche dell'utente}}

**Quando NON usarla:** {{casi fuori portata, limiti del metodo}}

## Input necessari
| Input | Obbligatorio | Default dell'autore | Note |
|---|---|---|---|
| {{input}} | sì/no | {{valore usato nel video}} [{{mm:ss}}] | {{come ottenerlo}} |

**Prerequisiti:** {{strumenti, versioni lette a schermo, account, file}} [{{mm:ss}}]

## Output atteso
{{Cosa deve esistere alla fine: file, formato, aspetto, criteri numerici.}}

## Procedura
1. **{{Azione}}** — {{dove: `Menu` › `Pannello` › `Campo`}}, {{valore}}. Perché: {{motivo dichiarato o *(dedotto)*}}. [{{mm:ss}}]({{link}})
2. …

## Decisioni dell'autore
### Cosa osserva
- {{segnale che guarda (indicatore, anteprima, numero, messaggio)}} → {{cosa ne conclude}} [{{mm:ss}}]

### Come sceglie
- **{{bivio}}:** se {{condizione osservabile}} → {{opzione A}}; altrimenti → {{opzione B}}. Motivo: {{…}} [{{mm:ss}}]

### Quando corregge il tiro
- **Sintomo:** {{cosa vede che non va}} → **Correzione:** {{cosa cambia, di quanto}} → **Fatto quando:** {{criterio}} [{{mm:ss}}]

## Valori e impostazioni
| Parametro (originale) | Valore | Quando / perché | Fonte | Certezza |
|---|---|---|---|---|
| `{{param}}` | {{valore}} | {{contesto}} | [{{mm:ss}}] mostrato/detto | sicuro / probabile / ⚠️ INCERTO |

## Verifica del risultato
- [ ] {{controllo osservabile usato dall'autore}} [{{mm:ss}}]
- [ ] {{controllo aggiuntivo oggettivo (test, misura, confronto con il "dopo" del video)}}

## Errori comuni
- {{errore}} → {{come si riconosce}} → {{rimedio}} [{{mm:ss}}]

## Incertezze e limiti
- ⚠️ INCERTO: {{dettaglio}} — leggibile: {{…}}; candidati: {{…}}; da controllare a [{{mm:ss}}]({{link}}).
- {{parti del video saltate (sponsor, intro) o non verificate}}

## Personalizzazioni
<!-- Sezione dell'utente: /impara-da-video non la modifica mai. -->

## Indicazioni in conflitto
<!-- Solo se un video successivo contraddice quanto già presente: entrambe le versioni con fonte. -->

## Fonti
- V1: [{{titolo}}]({{link}}) — {{autore}}, visto il {{AAAA-MM-GG}}. Passaggi decisivi: [{{mm:ss}}]({{link}}), …
````
