#!/usr/bin/env python3
"""Scrive le card di Progetti e Lavori in docs/index.html a partire dai file dati.

  data/progetti.json -> card di "Altri progetti" (i progetti "in evidenza" hanno
                        una scena fatta su misura: qui si controllano solo i link)
  data/lavori.json   -> card della sezione Lavori

Le card vengono scritte tra due commenti segnaposto in index.html, così il sito
resta HTML statico (visibile anche ai motori di ricerca e senza JavaScript).
Il testo inglese viaggia nella card stessa, nell'attributo data-en.

Uso (dalla cartella del repository):
  python3 scripts/genera-schede.py           aggiorna index.html
  python3 scripts/genera-schede.py --check   controlla soltanto: esce con errore se index.html non è allineato

Dopo questo script va lanciato scripts/aggiorna-versioni.py (le immagini sono collegate con ?v=).
Solo la libreria standard di Python, nessuna dipendenza.
"""
import json
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / 'docs'          # cartella pubblicata da GitHub Pages
PAGE = SITE / 'index.html'
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'
# Testo del pulsante delle card progetto: chiavi già tradotte nel dizionario di script.js
BUTTONS = {
    'repo': ('p.go.repo', 'Codice su GitHub'),
    'sito': ('w.site', 'Visita il sito'),
    'documento': ('p.go.doc', 'Leggi il documento'),
}
LOGO_STYLES = {'pieno': ' client-logo-full', 'zoom': ' client-logo-zoom', None: ''}


class DataError(Exception):
    pass


def text(s):
    return escape(s, quote=False)


def attr(s):
    return escape(s, quote=True)


def bilingual(tag, value, cls=None, extra=''):
    """Elemento con il testo italiano e, se diverso, quello inglese in data-en."""
    it, en = value['it'], value.get('en')
    c = f' class="{cls}"' if cls else ''
    # data-en finisce in innerHTML come l'italiano: va protetto due volte (testo, poi attributo)
    d = f' data-en="{attr(text(en))}"' if en and en != it else ''
    return f'<{tag}{c}{extra}{d}>{text(it)}</{tag}>'


def need(item, *keys):
    for k in keys:
        if not item.get(k):
            raise DataError(f'"{item.get("id", "?")}": manca il campo "{k}"')


def card_progetto(p):
    need(p, 'id', 'nome', 'link', 'pulsante', 'etichetta', 'descrizione', 'logo')
    if p['pulsante'] not in BUTTONS:
        raise DataError(f'"{p["id"]}": pulsante "{p["pulsante"]}" non valido (usa: {", ".join(BUTTONS)})')
    logo = p['logo']
    key, label = BUTTONS[p['pulsante']]
    icon = 'app-icon app-icon-pad' if logo.get('margine') else 'app-icon'
    return f'''<a class="card reveal" href="{attr(p['link'])}" target="_blank" rel="noopener">
  <div class="card-media {attr(logo['sfondo'])}">
    <img class="{icon}" src="{attr(logo['file'])}?v=" alt="{attr(logo['alt'])}" width="132" height="132">
  </div>
  <div class="card-body">
    {bilingual('p', p['etichetta'], 'card-tag')}
    <h3>{text(p['nome'])}</h3>
    {bilingual('p', p['descrizione'])}
    <span class="card-go"><span data-i18n="{key}">{label}</span>{ARROW}</span>
  </div>
</a>'''


def card_lavoro(w):
    need(w, 'id', 'nome', 'link', 'descrizione', 'colori', 'logo')
    a, b = w['colori']
    logo = w['logo']
    if logo.get('stile') not in LOGO_STYLES:
        raise DataError(f'"{w["id"]}": stile del logo "{logo.get("stile")}" non valido (usa: pieno, zoom)')
    return f'''<a class="client reveal" href="{attr(w['link'])}" target="_blank" rel="noopener" style="--brand-a: {attr(a)}; --brand-b: {attr(b)};">
  <div class="client-brand"><span class="client-logo{LOGO_STYLES[logo.get('stile')]}"><img src="{attr(logo['file'])}?v=" alt="{attr(logo['alt'])}" loading="lazy"></span></div>
  <div class="client-body">
    <h3>{text(w['nome'])}</h3>
    {bilingual('p', w['descrizione'])}
    <span class="link-arrow" data-i18n="w.site">Visita il sito</span>
  </div>
</a>'''


def check_featured(progetti, html, problems):
    """Le scene in evidenza sono scritte a mano: i loro link devono coincidere con il file dati."""
    for p in progetti:
        if p.get('posizione') != 'evidenza':
            continue
        for k in ('link', 'codice'):
            url = p.get(k)
            if url and f'href="{url}"' not in html:
                problems.append(f'In evidenza "{p["id"]}": il link {k} {url} non compare nella scena di index.html')
        if text(p['descrizione']['it']) not in html:
            problems.append(f'In evidenza "{p["id"]}": la descrizione italiana non coincide con quella della scena')


def fill(html, name, cards, indent):
    start = f'<!-- schede:{name} inizio'
    end = f'<!-- schede:{name} fine -->'
    m = re.search(rf'(?P<open>[ \t]*{re.escape(start)}[^\n]*\n)(?P<body>.*?)(?P<close>[ \t]*{re.escape(end)})', html, re.S)
    if not m:
        raise DataError(f'Segnaposto "{start} ... {end}" non trovato in index.html')
    pad = ' ' * indent
    body = ''.join('\n'.join(pad + line for line in card.split('\n')) + '\n' for card in cards)
    return html[:m.start('body')] + body + html[m.end('body'):]


def main() -> int:
    check = '--check' in sys.argv[1:]
    try:
        progetti = json.loads((ROOT / 'data/progetti.json').read_text(encoding='utf-8'))['progetti']
        lavori = json.loads((ROOT / 'data/lavori.json').read_text(encoding='utf-8'))['lavori']
        ids = [x.get('id') for x in progetti + lavori]
        dup = {i for i in ids if ids.count(i) > 1}
        if dup:
            raise DataError(f'id ripetuti: {", ".join(sorted(dup))}')
        for x in progetti:
            if x.get('posizione') not in ('card', 'evidenza'):
                raise DataError(f'"{x.get("id")}": posizione deve essere "card" o "evidenza"')
        html = PAGE.read_text(encoding='utf-8')
        new = fill(html, 'progetti', [card_progetto(p) for p in progetti if p['posizione'] == 'card'], 10)
        new = fill(new, 'lavori', [card_lavoro(w) for w in lavori], 10)
    except (DataError, KeyError, ValueError) as e:
        print(f'Errore nei dati: {e}', file=sys.stderr)
        return 2

    # Il confronto ignora il valore di ?v=, che è compito di aggiorna-versioni.py
    same = re.sub(r'\?v=[^"]*', '?v=', new) == re.sub(r'\?v=[^"]*', '?v=', html)
    problems = []
    check_featured(progetti, new, problems)
    for line in problems:
        print('Attenzione: ' + line, file=sys.stderr)

    if same:
        print('Schede già aggiornate.')
    elif check:
        print('Le schede in index.html non corrispondono ai file dati: lancia python3 scripts/genera-schede.py')
    else:
        # Conserva le versioni già calcolate dove l'immagine è la stessa
        old_versions = dict(re.findall(r'src="([^"?]+)\?v=([^"]*)"', html))
        new = re.sub(r'src="([^"?]+)\?v="', lambda m: f'src="{m.group(1)}?v={old_versions.get(m.group(1), "")}"', new)
        PAGE.write_text(new, encoding='utf-8')
        print(f'Schede aggiornate: {sum(p["posizione"] == "card" for p in progetti)} progetti, {len(lavori)} lavori.')
    return 1 if (check and not same) or problems else 0


if __name__ == '__main__':
    sys.exit(main())
