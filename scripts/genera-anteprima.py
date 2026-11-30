#!/usr/bin/env python3
"""Rigenera l'immagine di anteprima dei link (Open Graph) del sito.

Sorgente:  originali/anteprima-social.html  (1200×630, modificabile come una pagina web)
Risultato: docs/assets/img/anteprima-social.jpg

Usa Google Chrome in modalità headless per fotografare la pagina e `sips` (incluso in macOS)
per convertirla in JPEG. Va lanciato a mano solo quando cambia la grafica dell'anteprima:
non fa parte dei controlli automatici. Dopo, lanciare scripts/aggiorna-versioni.py.

Uso:  python3 scripts/genera-anteprima.py     (CHROME=/percorso/di/chrome per un altro browser)
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'originali' / 'anteprima-social.html'
OUTPUT = ROOT / 'docs' / 'assets' / 'img' / 'anteprima-social.jpg'
CHROME = os.environ.get('CHROME', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')


def main() -> int:
    if not Path(CHROME).exists():
        print(f'Chrome non trovato in {CHROME}: indica il percorso con CHROME=...', file=sys.stderr)
        return 2
    if not shutil.which('sips'):
        print('Serve il comando sips (macOS) per la conversione in JPEG.', file=sys.stderr)
        return 2
    with tempfile.TemporaryDirectory() as tmp:
        png = Path(tmp) / 'anteprima.png'
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars',
                        '--force-device-scale-factor=1', '--window-size=1200,630',
                        '--virtual-time-budget=2000', f'--user-data-dir={tmp}/profilo',
                        f'--screenshot={png}', SOURCE.as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '88', str(png), '--out', str(OUTPUT)],
                       check=True, stdout=subprocess.DEVNULL)
    print(f'Anteprima salvata in {OUTPUT.relative_to(ROOT)} ({OUTPUT.stat().st_size // 1024} KB)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
