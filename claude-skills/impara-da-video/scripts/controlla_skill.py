#!/usr/bin/env python3
"""Controlla una skill appresa da video prima di consegnarla.

Uso:
  python3 -I controlla_skill.py <percorso/SKILL.md>

Verifica: frontmatter (name = cartella, kebab-case; description <= 200 caratteri per poterla
caricare su claude.ai), sezioni obbligatorie, un timestamp per ogni passo della Procedura,
segnaposto del modello rimasti, incertezze dichiarate. Esce con 1 se trova errori.
Solo libreria standard.
"""
import re
import sys
from pathlib import Path

SEZIONI = {
    'Quando usarla': r'quando usarla',
    'Input': r'\binput\b',
    'Output': r'\boutput\b|cosa produce',
    'Procedura': r'procedura',
    'Decisioni dell\'autore': r'decisioni',
    'Verifica': r'verific',
    'Fonti': r'\bfonti\b',
}
CITAZIONE = re.compile(r'\[(?:V\d+\s+)?\d{1,3}:\d{2}(?::\d{2})?\]|[?&]t=\d+s?|@\s?\d{1,3}:\d{2}')
SEGNAPOSTO = re.compile(r'\{\{[^}]*\}\}|\bTODO\b')


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    p = Path(sys.argv[1]).expanduser()
    if p.is_dir():
        p = p / 'SKILL.md'
    if not p.is_file():
        sys.exit(f'Non trovato: {p}')
    testo = p.read_text(encoding='utf-8')
    errori, avvisi = [], []

    m = re.match(r'^---\n(.*?)\n---\n', testo, re.S)
    if not m:
        errori.append('Frontmatter YAML mancante (--- ... ---) in testa al file.')
        fm = {}
    else:
        fm = {}
        for riga in m.group(1).splitlines():
            if ':' in riga and not riga.startswith(' '):
                k, v = riga.split(':', 1)
                fm[k.strip()] = v.strip().strip('"\'')
    nome = fm.get('name', '')
    descr = fm.get('description', '')
    if not nome:
        errori.append('Manca «name» nel frontmatter.')
    else:
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', nome) or len(nome) > 64:
            errori.append(f'name «{nome}»: usa minuscole, cifre e trattini (max 64).')
        if nome != p.parent.name:
            errori.append(f'name «{nome}» diverso dalla cartella «{p.parent.name}».')
    if not descr:
        errori.append('Manca «description» nel frontmatter.')
    elif len(descr) > 1024:
        errori.append(f'description di {len(descr)} caratteri (max 1024).')
    elif len(descr) > 200:
        avvisi.append(f'description di {len(descr)} caratteri: claude.ai accetta max 200 per il caricamento.')

    titoli = re.findall(r'^#{2,3}\s+(.+)$', testo, re.M)
    for nome_sez, pat in SEZIONI.items():
        if not any(re.search(pat, t, re.I) for t in titoli):
            errori.append(f'Sezione mancante: {nome_sez}.')

    proc = re.search(r'^##\s+[^\n]*procedura[^\n]*\n(.*?)(?=^##\s)', testo, re.S | re.I | re.M)
    if proc:
        passi = re.findall(r'^\s*(\d+)\.\s+(.+(?:\n(?!\s*\d+\.\s)(?!#).+)*)', proc.group(1), re.M)
        if not passi:
            errori.append('La Procedura non ha passi numerati (1. 2. 3.).')
        senza = [n for n, corpo in passi if not CITAZIONE.search(corpo) and '(dedotto)' not in corpo]
        if senza:
            errori.append('Passi senza timestamp del video: ' + ', '.join(senza)
                          + ' (aggiungi [mm:ss] o marca il passo come *(dedotto)* con motivazione).')
        dedotti = [n for n, corpo in passi if '(dedotto)' in corpo]
        if dedotti:
            avvisi.append('Passi dedotti (senza prova diretta): ' + ', '.join(dedotti))

    resti = sorted(set(SEGNAPOSTO.findall(testo)))
    if resti:
        errori.append('Segnaposto del modello rimasti: ' + ', '.join(resti[:8]))
    incerti = testo.count('⚠️ INCERTO')
    citazioni = len(CITAZIONE.findall(testo))

    print(f'File: {p}')
    print(f'name: {nome or "—"} | description: {len(descr)} caratteri | citazioni temporali: {citazioni}'
          f' | incertezze dichiarate: {incerti}')
    for e in errori:
        print(f'ERRORE: {e}')
    for a in avvisi:
        print(f'AVVISO: {a}')
    if not errori:
        print('OK: struttura valida.')
    sys.exit(1 if errori else 0)


if __name__ == '__main__':
    main()
