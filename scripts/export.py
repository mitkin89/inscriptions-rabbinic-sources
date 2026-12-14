#!/usr/bin/env python3
"""Exportiert den Datensatz aus Safran (https://github.com/mitkin89/Safran, app/tools/ciip/).
Aufruf: python3 scripts/export.py PFAD/ZU/Safran/app
Schreibt data/inscriptions.{json,tsv}, data/references.{json,tsv}, data/online-sources.json und manifest.json.
Ausgelassen wird das Feld „find“ (Fundangabe im Wortlaut der Edition): kein Text aus den Editionen."""
import csv, hashlib, json, os, sys
APP = sys.argv[1]
OUT = os.path.join(os.path.dirname(__file__), '..')
src = json.load(open(os.path.join(APP, 'tools', 'ciip', 'inscriptions.json'), encoding='utf-8'))
online = json.load(open(os.path.join(APP, 'tools', 'ciip', 'online-sources.json'), encoding='utf-8'))
ART = {'name': 'name', 'quote': 'quotation', 'rabbinic': 'rabbinic parallel', 'history': 'history', 'place': 'place',
       'priest': 'priests', 'magic': 'amulet/curse', 'word': 'word', 'motif': 'motif'}
F = [('id', None), ('corpus', 'c'), ('number', 'n'), ('siglum', 'sig'), ('volume', 'vol'), ('page', 'p'), ('introduction', 'intro'),
     ('author', 'au'), ('site', 'site'), ('site_en', 'site_en'), ('title', 't'), ('title_en', 't_en'), ('lon', None), ('lat', None),
     ('date_de', 'date'), ('date_en', 'date_en'), ('topic_de', 'k'), ('topic_en', 'k_en'), ('kind', 'a'),
     ('personal_names', 'pn'), ('personal_names_en', 'pn_en'), ('also_published_as', 'x')]
ins = []
for i, x in src['ins'].items():
    r = {}
    for name, k in F:
        if name == 'id': r[name] = i
        elif name in ('lon', 'lat'): r[name] = (x.get('g') or [None, None])[0 if name == 'lon' else 1]
        elif name == 'introduction': r[name] = bool(x.get('intro'))
        elif name == 'kind': r[name] = ART.get(x.get('a'), x.get('a'))
        else: r[name] = x.get(k)
    ins.append(r)
refs = [{'passage': r[0], 'inscription': r[1], 'cited_as': r[2], 'page': r[3] if len(r) > 3 else None,
         'source_type': 'bible/second temple/other' if len(r) > 4 and r[4] else 'rabbinic'} for r in src['refs']]
def tsv(path, rows):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(rows[0].keys())
        for r in rows: w.writerow(['; '.join(v) if isinstance(v, list) else '' if v is None else v for v in r.values()])
D = os.path.join(OUT, 'data')
json.dump(ins, open(os.path.join(D, 'inscriptions.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(refs, open(os.path.join(D, 'references.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
tsv(os.path.join(D, 'inscriptions.tsv'), ins); tsv(os.path.join(D, 'references.tsv'), refs)
json.dump(online, open(os.path.join(D, 'online-sources.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
man = {'files': {f: hashlib.sha256(open(os.path.join(D, f), 'rb').read()).hexdigest() for f in sorted(os.listdir(D))},
       'counts': {'inscriptions_and_sections': len(ins), 'references': len(refs),
                  'rabbinic_references': sum(r['source_type'] == 'rabbinic' for r in refs)}}
json.dump(man, open(os.path.join(OUT, 'manifest.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(man['counts'])
