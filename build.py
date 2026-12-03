#!/usr/bin/env python3
"""Compila src/*.md (formato del curso) a content/*.json y valida todo."""
import json, os, re, sys, glob, unicodedata
from fractions import Fraction

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, 'src'); OUT = os.path.join(BASE, 'content')
os.makedirs(OUT, exist_ok=True)
E = []; W = []
BOX = {'tip', 'nota', 'clave', 'salud', 'examen', 'error'}


def num(v):
    v = v.replace('−', '-').strip()
    if '/' in v:
        a, b = v.split('/')
        return float(Fraction(a) / Fraction(b))
    return float(v)


def chk(where, s):
    if s.count('**') % 2: E.append(f'{where}: ** impar')
    if s.count('==') % 2: E.append(f'{where}: == impar')
    if s.count('{') != s.count('}'): E.append(f'{where}: llaves desbalanceadas')


def cells(line):
    s = line.strip()
    if s.startswith('|'): s = s[1:]
    if s.endswith('|'): s = s[:-1]
    out, cur, d = [], '', 0
    for ch in s:
        if ch == '{': d += 1
        elif ch == '}': d -= 1
        if ch == '|' and d == 0:
            out.append(cur.strip()); cur = ''
        else:
            cur += ch
    out.append(cur.strip())
    return out


def parse_file(path, mod):
    fn = os.path.basename(path)
    topics, idx, passages = mod['topics'], mod['idx'], mod['passages']
    st_ = {'T': None, 'item': None, 'target': None, 'para': [], 'last': None, 'pas': None, 'fig': None}

    def where(n): return f'{fn}:{n}'

    def flush():
        if st_['para'] and st_['target'] is not None:
            st_['target'].append(['p', ' '.join(st_['para'])])
        st_['para'] = []

    def close_item():
        it, T = st_['item'], st_['T']
        if not it: return
        k, n = it['k'], it['n']
        if k == 'ex':
            if not it['steps']: E.append(f'{where(n)}: ejemplo sin pasos')
            T['E'].append([it['q'], it['steps']])
        elif k == 'x':
            q = '\n'.join(it['ql']); s = '\n'.join(it['s'])
            if not q: E.append(f'{where(n)}: ejercicio sin enunciado')
            if not s: E.append(f'{where(n)}: ejercicio sin solución')
            x = {'q': q, 't': it['t'], 's': s}
            if it['t'] == 'm':
                if it['a'] is None or len(it['o']) < 2 or it['plus'] != 1:
                    E.append(f'{where(n)}: opción múltiple mal formada')
                x['o'] = it['o']; x['a'] = it['a']
            elif it['t'] == 'n':
                if it['a'] is None: E.append(f'{where(n)}: falta respuesta numérica')
                x['a'] = it['a']; x['tol'] = it['tol']
            else:
                if not it['a']: E.append(f'{where(n)}: falta respuesta de texto')
                x['a'] = it['a']
            T['X'].append(x)
        elif k == 'q':
            q = '\n'.join(it['ql']); w = '\n'.join(it['s'])
            if len(it['o']) != 3 or it['plus'] != 1:
                E.append(f'{where(n)}: el quiz necesita 3 opciones y 1 correcta (tiene {len(it["o"])} y {it["plus"]} correctas)')
            if not w: E.append(f'{where(n)}: quiz sin explicación')
            if not q: E.append(f'{where(n)}: quiz sin pregunta')
            o = {'q': q, 'o': it['o'], 'a': it['a'], 'w': w}
            if it.get('p'): o['p'] = it['p']
            if it.get('b'): o['b'] = 1
            if it.get('r'): o['r'] = 1
            if it.get('g'): o['g'] = it['g']
            if it.get('b') and it.get('r'): E.append(f'{where(n)}: b=1 y r=1 no se combinan')
            T['Q'].append(o)
        elif k == 'pq':
            q = '\n'.join(it['ql']); w = '\n'.join(it['s'])
            if len(it['o']) != 3 or it['plus'] != 1:
                E.append(f'{where(n)}: la pregunta piloto necesita 3 opciones y 1 correcta (tiene {len(it["o"])} y {it["plus"]} correctas)')
            if not w: E.append(f'{where(n)}: pregunta piloto sin explicación')
            if not q: E.append(f'{where(n)}: pregunta piloto sin enunciado')
            o = {'q': q, 'o': it['o'], 'a': it['a'], 'w': w, 't': it['tt'], 's': it['ss'], '_n': where(n)}
            if it['pp']: o['p'] = it['pp']
            mod['pilot'].append(o)
        st_['item'] = None

    lines = open(path, encoding='utf-8').read().split('\n')
    for n, raw in enumerate(lines, 1):
        line = raw.rstrip(); st = line.strip()
        fg = st_['fig']
        if fg is not None:
            if st == '@endfig':
                svg = ' '.join(fg['l'])
                if not svg.startswith('<svg') or not svg.endswith('</svg>'): E.append(f"{where(n)}: la figura {fg['id']} debe ser un <svg> completo")
                if 'viewBox' not in svg: E.append(f"{where(n)}: la figura {fg['id']} no tiene viewBox")
                if fg['id'] in mod['figs']: E.append(f"{where(n)}: figura repetida {fg['id']}")
                mod['figs'][fg['id']] = {'a': fg['a'], 's': svg}
                st_['fig'] = None
            elif st:
                fg['l'].append(st)
            continue
        pas = st_['pas']
        if pas is not None:
            if st == '@endp':
                if st_['para']: pas['b'].append('\n'.join(st_['para'])); st_['para'] = []
                passages[pas['id']] = {'t': pas['t'], 'n': pas['n'], 'b': pas['b']}
                st_['pas'] = None
            elif not st:
                if st_['para']: pas['b'].append('\n'.join(st_['para'])); st_['para'] = []
            else:
                chk(where(n), st); st_['para'].append(st)
            continue
        if st.startswith('@'):
            d, _, rest = st[1:].partition(' '); rest = rest.strip()
            close_item(); flush()
            T = st_['T']
            if d == 'topic':
                tid, _, title = rest.partition('|'); tid = tid.strip(); title = title.strip()
                if tid in idx:
                    T = idx[tid]
                    if title: T['t'] = title
                else:
                    T = {'id': tid, 't': title, 'd': '', 'sub': '', 'obj': [], 'L': [], 'E': [], 'X': [], 'Q': [], 'F': [], 'R': []}
                    idx[tid] = T; topics.append(T); mod['seq'].append(['own', tid])
                st_['T'] = T; st_['target'] = T['L']; st_['last'] = None
            elif d == 'p':
                parts = [x.strip() for x in rest.split('|')]
                st_['pas'] = {'id': parts[0], 't': parts[1] if len(parts) > 1 else '', 'n': parts[2] if len(parts) > 2 else '', 'b': []}
            elif d == 'fig':
                fid, _, alt = rest.partition('|')
                if not alt.strip(): E.append(f'{where(n)}: @fig sin texto alternativo')
                st_['fig'] = {'id': fid.strip(), 'a': alt.strip(), 'l': []}
            elif d == 'ref':
                tid, _, sub = rest.partition('|')
                mod['seq'].append(['ref', tid.strip(), sub.strip(), where(n)])
                st_['T'] = None; st_['target'] = None
            elif d == 'pq':
                it = {'k': 'pq', 'ql': [], 'o': [], 'a': None, 's': [], 'n': n, 'plus': 0, 'tt': '', 'ss': '', 'pp': ''}
                for kv in rest.split():
                    k2, _, v2 = kv.partition('=')
                    if k2 == 't': it['tt'] = v2
                    elif k2 == 's': it['ss'] = v2
                    elif k2 == 'p': it['pp'] = v2
                    else: E.append(f'{where(n)}: parámetro desconocido en @pq: {kv}')
                if not it['tt']: E.append(f'{where(n)}: @pq sin t=')
                st_['item'] = it
            elif T is None:
                E.append(f'{where(n)}: directiva antes de @topic')
            elif d == 'sub': T['sub'] = rest
            elif d == 'desc': T['d'] = rest
            elif d == 'obj': T['obj'].append(rest); chk(where(n), rest)
            elif d == 'ex':
                st_['item'] = {'k': 'ex', 'q': rest, 'steps': [], 'n': n}; chk(where(n), rest)
            elif d == 'x':
                it = {'k': 'x', 'ql': [], 'o': [], 'a': None, 's': [], 'n': n, 't': 'n', 'tol': 0, 'plus': 0}
                spec = rest.split()
                if not spec:
                    E.append(f'{where(n)}: @x sin tipo')
                elif spec[0].startswith('n='):
                    try: it['a'] = num(spec[0][2:])
                    except Exception: E.append(f'{where(n)}: número inválido {spec[0]}')
                    for s2 in spec[1:]:
                        if s2.startswith('tol='): it['tol'] = num(s2[4:])
                elif spec[0] == 'm':
                    it['t'] = 'm'
                elif spec[0].startswith('s='):
                    it['t'] = 's'; it['a'] = [a.strip() for a in rest[2:].split('|') if a.strip()]
                else:
                    E.append(f'{where(n)}: tipo de ejercicio desconocido {spec[0]}')
                st_['item'] = it
            elif d == 'q':
                it = {'k': 'q', 'ql': [], 'o': [], 'a': None, 's': [], 'n': n, 'plus': 0}
                for kv in rest.split():
                    k2, _, v2 = kv.partition('=')
                    if k2 == 'p': it['p'] = v2
                    elif k2 == 'b': it['b'] = 1
                    elif k2 == 'r': it['r'] = 1
                    elif k2 == 'g': it['g'] = v2
                    else: E.append(f'{where(n)}: parámetro desconocido en @q: {kv}')
                st_['item'] = it
            elif d == 'f':
                a, sep, b = rest.partition('::')
                if not sep: E.append(f'{where(n)}: tarjeta sin ::')
                T['F'].append([a.strip(), b.strip()]); chk(where(n), rest)
            elif d == 'r':
                T['R'].append(rest); chk(where(n), rest)
            else:
                E.append(f'{where(n)}: directiva desconocida @{d}')
            continue
        it = st_['item']
        if it is not None:
            if not st: continue
            chk(where(n), st)
            if it['k'] == 'ex':
                if st.startswith('> '): it['steps'].append(st[2:].strip())
                elif it['steps']: it['steps'][-1] += ' ' + st
                else: it['q'] += ' ' + st
                continue
            if st.startswith('+ ') and not it['s']:
                it['o'].append(st[2:].strip()); it['a'] = len(it['o']) - 1; it['plus'] += 1
            elif st.startswith('- ') and not it['s'] and (it['k'] in ('q', 'pq') or it.get('t') == 'm'):
                it['o'].append(st[2:].strip())
            elif st.startswith('= '):
                it['s'].append(st[2:].strip())
            elif it['s']:
                it['s'].append(st)
            elif it['o']:
                E.append(f'{where(n)}: texto después de las opciones')
            else:
                it['ql'].append(st)
            continue
        T = st_['T']
        if T is None:
            if st: E.append(f'{where(n)}: texto fuera de un tema')
            continue
        if not st:
            flush(); st_['last'] = None; continue
        chk(where(n), st)
        tgt = st_['target']; last = st_['last']
        if st.startswith('## '):
            flush(); T['L'].append(['h', st[3:].strip()]); st_['target'] = T['L']; st_['last'] = None
        elif st.startswith('### '):
            flush(); tgt.append(['h4', st[4:].strip()]); st_['last'] = None
        elif st == '!end':
            flush(); st_['target'] = T['L']; st_['last'] = None
        elif re.match(r'^!(\w+)(\s|$)', st):
            flush(); m = re.match(r'^!(\w+)\s*(.*)$', st)
            if m.group(1) not in BOX: E.append(f'{where(n)}: caja desconocida {m.group(1)}')
            b = ['box', m.group(1), m.group(2).strip(), []]; T['L'].append(b)
            st_['target'] = b[3]; st_['last'] = None
        elif st.startswith('[[fig:') and st.endswith(']]'):
            flush(); tgt.append(['fig', st[6:-2]]); st_['last'] = None
        elif st.startswith('- '):
            flush()
            if last == 'ul': tgt[-1][1].append(st[2:].strip())
            else: tgt.append(['ul', [st[2:].strip()]]); st_['last'] = 'ul'
        elif re.match(r'^\d+\.\s', st):
            flush(); txt = re.sub(r'^\d+\.\s+', '', st)
            if last == 'ol': tgt[-1][1].append(txt)
            else: tgt.append(['ol', [txt]]); st_['last'] = 'ol'
        elif st.startswith('|'):
            flush()
            if re.match(r'^\|[\s:\-|]+\|?$', st): continue
            row = cells(st)
            if last == 'tb': tgt[-1][1].append(row)
            else: tgt.append(['tb', [row]]); st_['last'] = 'tb'
        elif st.startswith('> ') or st == '>':
            flush(); txt = st[2:] if len(st) > 1 else ''
            if last == 'bq': tgt[-1][1] += '\n' + txt
            else: tgt.append(['bq', txt]); st_['last'] = 'bq'
        else:
            st_['para'].append(st); st_['last'] = 'p'
    close_item(); flush()
    if st_['pas'] is not None: E.append(f'{fn}: falta @endp')
    if st_['fig'] is not None: E.append(f'{fn}: falta @endfig')


def words(blocks):
    c = 0
    for b in blocks:
        if b[0] in ('p', 'h', 'h4', 'bq'): c += len(b[1].split())
        elif b[0] in ('ul', 'ol'): c += sum(len(x.split()) for x in b[1])
        elif b[0] == 'tb': c += sum(len(x.split()) for r in b[1] for x in r)
        elif b[0] == 'box': c += words(b[3])
    return c


def norm(s):
    s = unicodedata.normalize('NFD', str(s).lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'\s+', ' ', s.replace('-', ' ')).strip()


def main():
    mods = {}
    for path in sorted(glob.glob(os.path.join(SRC, '*.md'))):
        key = os.path.basename(path)[:-3].split('_')[0]
        mods.setdefault(key, {'topics': [], 'idx': {}, 'passages': {}, 'seq': [], 'pilot': [], 'figs': {}})
    # el archivo base primero, luego los _extra / _piloto
    for key in mods:
        files = sorted(glob.glob(os.path.join(SRC, key + '.md'))) + sorted(glob.glob(os.path.join(SRC, key + '_*.md')))
        for f in files: parse_file(f, mods[key])
    # mapa global de temas y anclas de secciones
    G = {}
    for key, mod in mods.items():
        for T in mod['topics']:
            if T['id'] in G: E.append(f'id repetido {T["id"]} en {key} y {G[T["id"]][0]}')
            G[T['id']] = (key, T)
            k = 0
            for b in T['L']:
                if b[0] == 'h': k += 1; b.append(f's{k}')
    qkey = lambda q: norm(q['q'] + ' || ' + ' | '.join(sorted(q['o'])))
    QT = {}
    for mod in mods.values():
        for T in mod['topics']:
            for q in T['Q']:
                k = qkey(q) + '|' + q.get('p', '')
                if k in QT: E.append(f'{T["id"]}: pregunta de quiz repetida (también en {QT[k]}): {q["q"][:50]}')
                QT[k] = T['id']
                if len(set(o.strip() for o in q['o'])) != 3: E.append(f'{T["id"]}: opciones repetidas en "{q["q"][:40]}"')
    QT = set(k.rsplit('|', 1)[0] for k in QT)
    PT = {}
    total = {'t': 0, 'q': 0, 'x': 0, 'f': 0, 'w': 0, 'p': 0}
    for key, mod in mods.items():
        guide = key == 'guia'
        for T in mod['topics']:
            k = sum(1 for b in T['L'] if b[0] == 'h')
            for q in T['Q']:
                if q.get('p') and q['p'] not in mod['passages']: E.append(f'{T["id"]}: texto {q["p"]} no existe')
                if q.get('g') and q['g'] not in mod['figs']: E.append(f'{T["id"]}: figura {q["g"]} no existe en {key}')
            if not guide:
                for name, val in (('t', T['t']), ('d', T['d'])):
                    if not val: E.append(f'{T["id"]}: falta {name}')
                if k == 0: E.append(f'{T["id"]}: lección sin secciones')
                for name, mn in (('obj', 2), ('E', 1), ('X', 3), ('Q', 6), ('F', 4), ('R', 3)):
                    if len(T[name]) < mn: W.append(f'{T["id"]}: {name}={len(T[name])} (mínimo {mn})')
        # secuencia del módulo: temas propios + temas compartidos (@ref)
        seq = []
        for e in mod['seq']:
            if e[0] == 'own':
                seq.append([e[1], mod['idx'][e[1]]['sub']])
            else:
                _, tid, sub, wh = e
                if tid not in G: E.append(f'{wh}: @ref a un tema que no existe: {tid}')
                elif G[tid][0] == key: E.append(f'{wh}: @ref a un tema del mismo módulo: {tid}')
                elif G[tid][0] == 'guia': E.append(f'{wh}: @ref a la guía: {tid}')
                else: seq.append([tid, sub])
        ids = [x[0] for x in seq]
        if len(ids) != len(set(ids)): E.append(f'{key}: tema repetido en la secuencia')
        seq_ids = set(ids)
        # banco del examen piloto
        pilot = []
        for pq in mod['pilot']:
            wh = pq.pop('_n')
            if pq['t'] not in G: E.append(f'{wh}: el tema {pq["t"]} no existe'); continue
            if pq['t'] not in seq_ids: E.append(f'{wh}: el tema {pq["t"]} no pertenece al módulo {key}')
            T = G[pq['t']][1]
            if pq.get('p') and pq['p'] not in mod['passages']: E.append(f'{wh}: texto {pq["p"]} no existe en {key}')
            nq = qkey(pq)
            if not pq.get('p') and nq in QT: E.append(f'{wh}: la pregunta piloto repite una pregunta de quiz')
            if not pq.get('p') and nq in PT: E.append(f'{wh}: pregunta piloto repetida ({PT[nq]})')
            PT[nq] = wh
            if len(set(o.strip() for o in pq['o'])) != 3: E.append(f'{wh}: opciones repetidas')
            anc = ''
            if pq['s']:
                kw = norm(pq['s'])
                hits = [b for b in T['L'] if b[0] == 'h' and kw in norm(b[1])]
                if not hits: E.append(f'{wh}: no hay sección "{pq["s"]}" en {pq["t"]}')
                else:
                    anc = hits[0][2]
                    if len(hits) > 1: W.append(f'{wh}: "{pq["s"]}" coincide con {len(hits)} secciones de {pq["t"]}')
            else:
                W.append(f'{wh}: pregunta piloto sin sección')
            pq['s'] = anc
            pilot.append(pq)
        out = {'topics': [{kk: vv for kk, vv in T.items()} for T in mod['topics']], 'passages': mod['passages'], 'seq': seq, 'pilot': pilot}
        if mod['figs']: out['figs'] = mod['figs']
        usedf = set(qq.get('g') for T in mod['topics'] for qq in T['Q'] if qq.get('g'))
        for fid in mod['figs']:
            if fid not in usedf: W.append(f'{key}: figura {fid} sin preguntas')
        with open(os.path.join(OUT, key + '.json'), 'w', encoding='utf-8') as fh:
            json.dump(out, fh, ensure_ascii=False, separators=(',', ':'))
        q = sum(len(T['Q']) for T in mod['topics']); x = sum(len(T['X']) for T in mod['topics']); qb = sum(1 for T in mod['topics'] for qq in T['Q'] if qq.get('b')); qr = sum(1 for T in mod['topics'] for qq in T['Q'] if qq.get('r'))
        f = sum(len(T['F']) for T in mod['topics']); w = sum(words(T['L']) for T in mod['topics'])
        refs = len(seq) - len(mod['topics'])
        print(f'{key:6} temas={len(mod["topics"]):2}{"+" + str(refs) + " compartidos" if refs else ""} quiz={q:3}{" (banco "+str(qb)+")" if qb else ""}{" (reservadas "+str(qr)+")" if qr else ""}{" figuras="+str(len(mod['figs'])) if mod['figs'] else ""} ejercicios={x:3} tarjetas={f:3} textos={len(mod["passages"]):2} piloto={len(pilot):3} palabras={w}')
        if not guide:
            for kk, v in (('t', len(mod['topics'])), ('q', q), ('x', x), ('f', f), ('w', w), ('p', len(pilot))): total[kk] += v
    print('TOTAL', total)
    for w_ in W: print('AVISO', w_)
    for e in E: print('ERROR', e)
    sys.exit(1 if E else 0)


if __name__ == '__main__':
    main()
