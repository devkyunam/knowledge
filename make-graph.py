"""주제 폴더를 읽어 index.html 을 만든다. 글이 늘면 다시 실행한다.
글 순서는 각 주제 index.html 의 목록 순서를 따르고, 글 맨 위에 "2 / 6"처럼 적는다. 최신순은 글에 적힌 날짜를 쓴다.
주제 점의 크기는 그 폴더의 글 수, 선은 글에 실제로 걸린 링크다."""
import re, json, pathlib
ROOT = pathlib.Path(__file__).parent
nodes, edges, seen = [], [], set()
for idx in sorted(ROOT.glob('*/index.html')):
    d = idx.parent.name; s = idx.read_text()
    items = re.findall(r'<li[^>]*><a href="([^"]+)"[^>]*><b>(.*?)</b>', s)
    nodes.append(dict(id=d, t=re.search(r'<h1>(.*?)</h1>', s)[1], u=f'{d}/index.html', n=len(items)))
    for i, (h, t) in enumerate(items, 1):
        f = ROOT / d / h; a = f.read_text()
        f.write_text(re.sub(r'(<nav class="top"><a href="index.html">[^<]*</a>)[^<]*</nav>', rf'\1 {i} / {len(items)}</nav>', a))
        day = '%s-%02d-%02d' % tuple(map(int, re.search(r'class="date">(\d+)년 (\d+)월 (\d+)일', a).groups()))
        s = re.sub(rf'<li[^>]*><a href="{re.escape(h)}"[^>]*>', f'<li data-day="{day}"><a href="{h}" data-n="{i}">', s)
        nodes.append(dict(id=f'{d}/{h}', t=t, u=f'{d}/{h}', g=d, o=i)); edges.append([d, f'{d}/{h}'])
    idx.write_text(s)
ids = {n['id'] for n in nodes}
for n in [n for n in nodes if 'g' in n]:
    s = (ROOT / n['u']).read_text(); s = s[:s.index('<nav class="end">')]
    for h in re.findall(r'href="([^":#]+\.html)"', s):
        to = str((ROOT / n['u']).parent.joinpath(h).resolve().relative_to(ROOT.resolve()))
        k = tuple(sorted((n['id'], to)))
        if to in ids and to != n['id'] and k not in seen: seen.add(k); edges.append(list(k))
page = (ROOT / 'graph-template.html').read_text()
(ROOT / 'index.html').write_text(page.replace('/*DATA*/', f'const N={json.dumps(nodes, ensure_ascii=False)},L={json.dumps(edges)};'))
print(', '.join(f"{n['t']} {n['n']}편" for n in nodes if 'n' in n), '| 글끼리 이은 선', len(seen))
