"""Texto Unicode local para LinkedIn. Víctor Estrada Díaz; HL3.

https://estradad.es/licencia.php
"""
import re
from urllib.parse import quote

SYMBOLS = {'pi': 'π', 'sqrt': '√', 'infty': '∞', 'cdot': '·',
           'lambda': 'λ', 'tau': 'τ', 'prime': '′', 'longmapsto': '↦',
           'times': '×', 'alpha': 'α', 'beta': 'β', 'gamma': 'γ',
           'neq': '≠', 'leq': '≤', 'geq': '≥', 'pm': '±', 'cdots': '⋯'}
SUP = dict(zip('0123456789+-=()nki', '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿᵏⁱ'))
SUB = dict(zip('0123456789+-=()knir', '₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₖₙᵢᵣ'))


def math_text(source):
    """Convierte el subconjunto usado en el artículo; rechaza órdenes desconocidas."""
    source = re.sub(r'\\(?:left|right)\b', '', source)
    index = 0

    def atom():
        nonlocal index
        while index < len(source) and source[index].isspace():
            index += 1
        if index >= len(source):
            raise ValueError('Fórmula incompleta')
        if source[index] == '{':
            index += 1
            return sequence(True)
        if source[index] == '\\':
            index += 1
            match = re.match(r'[A-Za-z]+', source[index:])
            if not match:
                raise ValueError('Orden matemática no admitida')
            command = match.group()
            index += len(command)
            if command == 'frac':
                numerator, denominator = atom(), atom()
                def group(value):
                    return value if re.fullmatch(r'[\wπ∞′]+', value) else '(' + value + ')'
                value = group(numerator) + '/' + group(denominator)
                # Agrupar la fracción completa si le sigue otro factor.
                following = source[index:].lstrip()
                if following and (following[0].isalnum() or following[0] in '\\('):
                    value = '(' + value + ')'
                return value
            if command == 'sqrt':
                value = atom()
                return '√' + (value if re.fullmatch(r'\w+', value) else '(' + value + ')')
            if command == 'sum':
                lower = upper = ''
                while index < len(source) and source[index] in '_^':
                    marker = source[index]
                    index += 1
                    value = atom()
                    if marker == '_':
                        lower = value
                    else:
                        upper = value
                return 'Σ[' + lower + '…' + upper + '] '
            if command in SYMBOLS:
                return SYMBOLS[command]
            raise ValueError('Orden matemática sin conversión: ' + command)
        value = source[index]
        index += 1
        return value

    def sequence(group=False):
        nonlocal index
        parts = []
        while index < len(source):
            if source[index].isspace():
                parts.append(' ')
                index += 1
                continue
            if source[index] == '}':
                if not group:
                    raise ValueError('Llave sin apertura')
                index += 1
                return ''.join(parts)
            if source[index] in '^_':
                marker = source[index]
                index += 1
                value = atom()
                mapping = SUP if marker == '^' else SUB
                if value == '′' and marker == '^':
                    parts.append(value)
                elif value and all(char in mapping for char in value):
                    parts.append(''.join(mapping[char] for char in value))
                else:
                    parts.append(marker + '(' + value + ')')
            else:
                parts.append(atom())
        if group:
            raise ValueError('Llave sin cierre')
        return ''.join(parts)

    return sequence().strip()


def article_text(markdown):
    markdown = re.sub(r'!\[[^\]]*\]\([^)]+\)', '', markdown)
    text = re.sub(r'\$\$(.*?)\$\$|\$([^$\n]+)\$',
                  lambda m: math_text(m.group(1) if m.group(1) is not None else m.group(2)),
                  markdown, flags=re.S)
    text = re.sub(r'^\s{0,3}#{1,6}\s+', '', text, flags=re.M)
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'\1 (\2)', text)
    text = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)
    text = re.sub(r'`([^`]+)`', r'\1', text)
    if '$' in text or re.search(r'\\[A-Za-z]+', text):
        raise ValueError('Quedan fórmulas sin convertir; revisar antes de generar el TXT')
    return re.sub(r'\n{3,}', '\n\n', text.replace('\r\n', '\n')).strip() + '\n'


def pdf_url(base):
    return 'https://estradad.es/teorias/pdf/CLASES/' + quote(base.with_suffix('.pdf').name)


def with_pdf_link(text, base):
    url = pdf_url(base)
    website = 'https://estradad.es/'
    text = text.rstrip()
    if text.endswith(website):
        text = text[:-len(website)].rstrip()
        if text.endswith('Web del autor:'):
            text = text[:-len('Web del autor:')].rstrip()
    if not text.endswith(url):
        text += '\n\nArtículo completo en PDF, con las fórmulas maquetadas y las referencias:\n' + url
    return text + '\n\nWeb del autor:\n' + website + '\n'
