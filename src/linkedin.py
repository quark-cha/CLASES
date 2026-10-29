"""Variantes LinkedIn locales de CLASES. Víctor Estrada Díaz; código HL3.

https://estradad.es/licencia.php
No publica en LinkedIn, web, GitHub ni Zenodo.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
from fuentes import write_current, encode
from linkedin_texto import article_text, with_pdf_link

ARTICLE = re.compile(r'^[A-Za-z]{2}_\d+(?:[_\-\s].*)?$')
FORMATS = {'.txt', '.md', '.pdf', '.html', '.docx', '.odt', '.json', '.lean', '.pl'}


def es_version_linkedin(path):
    path = Path(path)
    return path.stem.casefold().endswith('linkedin') and path.suffix.casefold() in FORMATS


def sha(data):
    return hashlib.sha256(data).hexdigest()


def preparar_variantes(root, crear=True, revisado=False):
    root = Path(root)
    state_file = root / 'logs/linkedin_estado.json'
    state = json.loads(state_file.read_text(encoding='utf-8')) if state_file.exists() else {}
    documents = [p for p in root.iterdir() if p.is_file() and p.suffix.casefold() in {'.md', '.txt'} and ARTICLE.fullmatch(p.stem)]
    variants = {p.name: p for p in documents if es_version_linkedin(p)}
    bases = [p for p in documents if p.suffix.casefold() == '.md' and not es_version_linkedin(p)]
    base_map = {}
    for base in bases:
        existing = [p for p in variants.values()
                    if p.stem[:-len('linkedin')].rstrip('_.- ').casefold() == base.stem.rstrip('_.- ').casefold()]
        if existing:
            base_map.update({p.name: base for p in existing})
        elif crear:
            variant = base.with_name(base.stem + '_linkedin.txt')
            variants[variant.name] = variant
            base_map[variant.name] = base
    prepared = []
    for variant in sorted(variants.values()):
        base = base_map.get(variant.name, variant.with_name(variant.stem[:-len('linkedin')].rstrip('_.- ') + '.md'))
        data = base.read_bytes() if base.exists() else None
        source_hash = sha(data) if data is not None else None
        previous = state.get(variant.name, {})
        current = variant.read_bytes() if variant.exists() else None
        if data is not None and variant.suffix.casefold() == '.txt':
            data = with_pdf_link(article_text(data.decode('utf-8-sig')), base).encode('utf-8')
        automatic = previous.get('automatic', current == data)
        if current is None:
            if data is None:
                raise ValueError(f'No hay texto para {variant.name}')
            write_current(variant, data)
            current, automatic = data, True
        elif previous and previous.get('source_sha256') != source_hash:
            if automatic and sha(current) == previous.get('variant_sha256') and data is not None:
                write_current(variant, data)
                current = data
            elif revisado:
                automatic = False
            else:
                raise ValueError(f'El artículo base cambió y {variant.name} tiene una edición propia; revisar ambas versiones y ejecutar --linkedin --revisado sin sobrescribirlas')
        elif previous and sha(current) != previous.get('variant_sha256'):
            automatic = False
        prepared.append((variant, base, source_hash, current, automatic, previous))
    return state_file, state, prepared


def generar_linkedin(root, publisher=None, crear=True, revisado=False):
    """Genera artículos TXT locales; conserva la edición del autor y no publica."""
    root = Path(root)
    state_file, state, variants = preparar_variantes(root, crear, revisado)
    results = []
    for variant, base, source_hash, data, automatic, previous in variants:
        destination = root / 'linkedin' / variant.with_suffix('.txt').name
        plain = article_text(data.decode('utf-8-sig')) if variant.suffix.casefold() == '.md' else data.decode('utf-8-sig')
        plain = with_pdf_link(plain, base)
        # Rechazar LaTeX pendiente incluso cuando la fuente ya sea TXT.
        if '$' in plain or re.search(r'\\[A-Za-z]+', plain):
            raise ValueError(f'Quedan fórmulas sin convertir en {variant.name}')
        if variant.read_bytes() != data or (base.exists() and sha(base.read_bytes()) != source_hash):
            raise RuntimeError('El texto cambió durante la generación')
        write_current(destination, plain.encode('utf-8'))
        state[variant.name] = {'source_sha256': source_hash, 'variant_sha256': sha(data),
                               'automatic': automatic, 'profile': 'linkedin-txt-unicode-v1',
                               'txt': str(destination.relative_to(root))}
        write_current(state_file, encode(state))
        results.append(destination)
    return results
