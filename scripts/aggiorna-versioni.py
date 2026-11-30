#!/usr/bin/env python3
"""Aggiorna la versione dei file locali collegati con ?v= nelle pagine HTML.

La versione è un'impronta del contenuto del file (primi 8 caratteri dello SHA-256):
cambia solo quando il file cambia davvero, così i visitatori ricevono subito
la nuova versione e continuano a usare quella in cache quando non serve.

Uso (dalla cartella del repository):
  python3 scripts/aggiorna-versioni.py           aggiorna le pagine
  python3 scripts/aggiorna-versioni.py --check   controlla soltanto: esce con errore se qualcosa non è aggiornato

Solo la libreria standard di Python, nessuna dipendenza.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / 'docs'          # cartella pubblicata da GitHub Pages
# Pagine da controllare: tutti gli HTML del sito, esclusi i file di prova locali (che iniziano con "_")
PAGES = [p for p in SITE.rglob('*.html')
         if not any(part.startswith(('_', '.')) for part in p.relative_to(SITE).parts)
         and 'vendor' not in p.parts]
# href="file?v=..." o src="file?v=..." con un percorso locale (niente http:, //, data:)
REF = re.compile(r'''(?P<attr>\b(?:href|src)=["'])(?P<path>(?![a-z]+:|//)[^"'?#]+)\?v=(?P<ver>[^"'#&]*)''', re.I)


def fingerprint(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:8]


def main() -> int:
    check = '--check' in sys.argv[1:]
    stale, missing = [], []
    for page in sorted(PAGES):
        text = page.read_text(encoding='utf-8')

        def bump(m: re.Match) -> str:
            rel = m.group('path')
            target = (SITE / rel.lstrip('/')) if rel.startswith('/') else (page.parent / rel)
            if not target.is_file():
                missing.append(f'{page.relative_to(ROOT)}: {rel}')
                return m.group(0)
            new = fingerprint(target)
            if new != m.group('ver'):
                stale.append(f'{page.relative_to(ROOT)}: {rel}  {m.group("ver")} -> {new}')
            return f'{m.group("attr")}{rel}?v={new}'

        updated = REF.sub(bump, text)
        if updated != text and not check:
            page.write_text(updated, encoding='utf-8')

    for line in missing:
        print(f'File non trovato: {line}', file=sys.stderr)
    if not stale:
        print('Versioni già aggiornate.')
    else:
        print(('Da aggiornare:' if check else 'Aggiornate:'))
        for line in dict.fromkeys(stale):   # stesso file collegato più volte: una riga sola
            print('  ' + line)
    return 1 if (check and stale) or missing else 0


if __name__ == '__main__':
    sys.exit(main())
