#!/usr/bin/env python3
"""Trova nel transcript i momenti in cui bisogna GUARDARE lo schermo e propone i --timestamps per Watch.

Uso:
  python3 -I cue.py <report-watch.md | transcript.txt | -> [--start T] [--end T]
                    [--offsets 0,2] [--max 40]

Legge le righe nel formato di Watch «[MM:SS] testo» (anche [H:MM:SS]).
Categorie (inglese + italiano):
  VALORE      valori, numeri con unità, «set it to», «impostalo a»
  VISIVO      deittici: «like this», «right here», «così», «come vedete»
  PRIMA_DOPO  before/after, confronto, risultato
  CORREZIONE  actually, undo, too much, «anzi», «annulla», «troppo»
  SCELTA      criteri e preferenze: depends, I prefer, rule of thumb, «dipende», «meglio»
  AZIONE_UI   click, select, drag, type, «clicca», «seleziona»
Le parole vengono pronunciate PRIMA dell'azione a schermo: per questo ogni cue genera
istanti successivi (--offsets, default 1,3 secondi).
Solo libreria standard.
"""
import argparse
import re
import sys

RIGA = re.compile(r'^\s*\[(?:(\d+):)?(\d+):(\d{2})\]\s*(.*)$')

CATEGORIE = {
    'VALORE': (3, [
        r'\bset (?:it|this|that|them|the \w+)?\s*(?:to|at)\b', r'\bset (?:the|this|that|your) \w+ (?:like|so|as)\b', r'\bchange (?:it|this|that)? ?to\b',
        r'\b(?:value|amount|setting) (?:of|to|is)\b', r'\bput (?:it|this)? ?(?:at|to)\b',
        r'\b\d+(?:[.,]\d+)?\s?(?:%|px|pt|ms|sec|seconds?|secondi|fps|db|hz|khz|mb|gb|kb|°|gradi|degrees|kw|kwh|bar|mm|cm|rpm)\b',
        r'\bimposta(?:lo|la|li|le|re|te)?\b', r'\bmett(?:i|ete|iamo)(?:lo|la|li|le)? (?:a|su)\b',
        r'\bporta(?:lo|la|te|re)? (?:a|su)\b', r'\bvalore\b', r'\bparametr[oi]\b',
    ]),
    'PRIMA_DOPO': (3, [
        r'\bbefore\b', r'\bafter\b', r'\bcompar(?:e|ed|ing|ison)\b', r'\bside[- ]by[- ]side\b',
        r'\bdifference\b', r'\bversus\b', r'\bvs\.?\b', r'\bresult\b', r'\bfinal (?:version|result|look)\b',
        r'\bnow (?:it|this|that) (?:looks|is|sounds|works)\b',
        r'\bprima\b', r'\bdopo\b', r'\bconfront[oa]\b', r'\bdifferenza\b', r'\brisultato\b', r'\bfinale\b',
        r'\b(?:adesso|ora) (?:è|e\') ', r'\bguardate la differenza\b',
    ]),
    'CORREZIONE': (3, [
        r'\bactually\b', r'\bwait\b', r'\boops\b', r'\bmistake\b', r'\bwrong\b', r'\bundo\b', r'\brevert\b',
        r'\btoo (?:much|little|high|low|big|small|strong|weak|bright|dark|fast|slow)\b', r'\bnot quite\b',
        r'\blet(?:\'s| me) (?:fix|change|redo|try again|go back)\b', r'\btweak\b', r'\bfine[- ]tune\b',
        r'\bbump (?:it|this) (?:up|down)\b', r'\bdial (?:it|this)? ?(?:back|down|up)\b',
        r'\banzi\b', r'\baspett[ai]\b', r'\bops\b', r'\berrore\b', r'\bsbagliat[oaie]\b', r'\bannull[aoi]\b',
        r'\btroppo\b', r'\bnon va\b', r'\bcorregg[oi]\b', r'\bsistem(?:o|iamo)\b', r'\britocc(?:o|hiamo)\b',
        r'\baggiust(?:o|iamo)\b', r'\bregol(?:o|iamo)\b', r'\btorn(?:o|iamo) indietro\b',
    ]),
    'VISIVO': (2, [
        r'\blike (?:this|that|so)\b', r'\bthis one\b', r'\b(?:right|over|up|down|in) here\b',
        r'\b(?:as )?you can see\b', r'\byou\'ll see\b', r'\blook (?:at|here)\b', r'\bnotice\b',
        r'\bwatch (?:this|what)\b', r'\bsee (?:this|that|how)\b', r'\bhere\'s\b',
        r'\bthis (?:button|menu|panel|tab|setting|option|field|box|slider|node|layer|icon|toggle|dropdown|window)\b',
        r'\bcosì\b', r'\bcosi\'', r'\bin questo modo\b', r'\bquesto qui\b', r'\bqui (?:sopra|sotto|a destra|a sinistra)\b',
        r'\bcome (?:vedete|vedi|potete vedere|puoi vedere)\b', r'\bguard(?:a|ate)\b', r'\bnot(?:a|ate)\b', r'\becco\b',
    ]),
    'SCELTA': (2, [
        r'\b(?:it )?depends\b', r'\bprefer\b', r'\bbetter (?:to|than)\b', r'\brather than\b', r'\binstead of\b',
        r'\balternatively\b', r'\bi (?:usually|always|never|tend to|like to)\b', r'\brule of thumb\b',
        r'\bthe (?:trick|key|secret)\b', r'\bimportant\b', r'\bmake sure\b', r'\bdon\'t\b', r'\bnever\b',
        r'\bdipende\b', r'\bpreferisco\b', r'\bmeglio\b', r'\bpiuttosto che\b', r'\bin alternativa\b',
        r'\bdi solito\b', r'\bregola\b', r'\btrucco\b', r'\bil segreto\b', r'\bimportante\b',
        r'\bfondamentale\b', r'\battenzione\b', r'\bmai\b', r'\bsempre\b',
    ]),
    'AZIONE_UI': (1, [
        r'\b(?:right[- ]|double[- ])?click(?:s|ed|ing)?\b', r'\bselect\b', r'\bdrag\b', r'\bdrop\b', r'\btype\b',
        r'\bpaste\b', r'\bcopy\b', r'\benable\b', r'\bdisable\b', r'\btoggle\b', r'\bturn (?:it )?(?:on|off)\b',
        r'\b(?:un)?check\b', r'\bopen (?:up )?the\b', r'\bgo (?:to|into|over to)\b', r'\bpress\b', r'\bhit\b',
        r'\bclicc(?:a|ate|o|hiamo)\b', r'\bselezion(?:a|ate|o|iamo)\b', r'\btrascin(?:a|ate|o|iamo)\b',
        r'\bdigit(?:a|ate|o)\b', r'\bincoll(?:a|ate|o)\b', r'\bcopi(?:a|ate|o)\b', r'\battiv(?:a|ate|o)\b',
        r'\bdisattiv(?:a|ate|o)\b', r'\bspunt(?:a|ate|o)\b', r'\bapr(?:i|ite|o)\b', r'\bvai (?:su|in|a)\b',
        r'\bprem(?:i|ete|o)\b', r'\besegu(?:i|ite|o)\b',
    ]),
}
COMPILATE = {k: (peso, [re.compile(p, re.I) for p in pats]) for k, (peso, pats) in CATEGORIE.items()}


def a_secondi(t):
    t = t.strip()
    if not t:
        return None
    tot = 0.0
    for p in t.split(':'):
        tot = tot * 60 + float(p)
    return tot


def fmt(sec):
    sec = max(0, int(round(sec)))
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    return f'{h}:{m:02d}:{s:02d}' if h else f'{m}:{s:02d}'


def leggi(percorso):
    testo = sys.stdin.read() if percorso == '-' else open(percorso, encoding='utf-8', errors='replace').read()
    righe = []
    for r in testo.splitlines():
        m = RIGA.match(r)
        if m:
            h, mm, ss, txt = m.groups()
            righe.append(((int(h or 0) * 3600) + int(mm) * 60 + int(ss), txt.strip()))
    return righe


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('transcript')
    ap.add_argument('--start')
    ap.add_argument('--end')
    ap.add_argument('--offsets', default='1,3', help='secondi da aggiungere a ogni cue (default 1,3)')
    ap.add_argument('--max', type=int, default=40, help='massimo di timestamp proposti (default 40)')
    a = ap.parse_args()

    righe = leggi(a.transcript)
    if not righe:
        sys.exit('Nessuna riga «[MM:SS] testo» trovata: passa il report di Watch o un transcript in quel formato.')
    lo, hi = a_secondi(a.start or ''), a_secondi(a.end or '')
    righe = [(t, x) for t, x in righe if (lo is None or t >= lo) and (hi is None or t <= hi)]
    offsets = [float(o) for o in a.offsets.split(',') if o.strip()]

    cue = []
    for t, txt in righe:
        cats = [k for k, (_, pats) in COMPILATE.items() if any(p.search(txt) for p in pats)]
        if cats:
            punteggio = sum(COMPILATE[k][0] for k in cats)
            cue.append((t, cats, txt, punteggio))

    print(f'## Cue dal transcript ({len(cue)} righe su {len(righe)})\n')
    print('| t | categorie | testo |')
    print('|---|---|---|')
    for t, cats, txt, _ in cue:
        print(f"| {fmt(t)} | {', '.join(cats)} | {txt.replace('|', '/')[:160]} |")

    # Scelta dei timestamp: prima i cue con punteggio più alto, poi ordine cronologico.
    scelti = []
    for t, _, _, _ in sorted(cue, key=lambda c: (-c[3], c[0])):
        for o in offsets:
            ts = t + o
            if hi is not None and ts > hi:
                continue
            if all(abs(ts - s) >= 1.0 for s in scelti):
                scelti.append(ts)
        if len(scelti) >= a.max:
            break
    scelti = sorted(scelti[:a.max])
    print('\n## Timestamp suggeriti per Watch\n')
    if scelti:
        print('--timestamps ' + ','.join(fmt(s) for s in scelti))
        tot = len({round(c[0] + o) for c in cue for o in offsets})
        if tot > len(scelti):
            print(f'\n_{tot - len(scelti)} istanti esclusi dal limite --max {a.max}: lavora per capitolo (--start/--end)._')
    else:
        print('_Nessun cue: affidati alla selezione per cambi di scena (balanced) e a --no-dedup._')
    conta = {}
    for _, cats, _, _ in cue:
        for k in cats:
            conta[k] = conta.get(k, 0) + 1
    print('\n## Conteggio per categoria\n')
    for k in CATEGORIE:
        print(f'- {k}: {conta.get(k, 0)}')


if __name__ == '__main__':
    main()
