"""블로그 그림용 SVG 조각과 아이콘, 움직이는 WebP 묶기.

쓰는 법 (python3.12 -I 로 돌릴 때):
    import sys; sys.path.insert(0, '<blog>/.claude/skills/blog-post/scripts')
    from svg_icons import *
    it = laptop(40, 40, 300) + server(94, 150) + [t(117, 210, '서버', 12, c=T, anchor='middle')]
    write_svg('/path/name.svg', 760, 270, it)

함수는 모두 SVG 요소 문자열의 리스트(t, l, path 는 문자열 하나)를 돌려준다.
색은 diagrams.md 규칙대로 회색 G 와 청록 T 만 쓰고, 청록 채우기는 TF 다.
아이콘 모양 보기: python3.12 -I svg_icons.py --gallery <out.svg>
"""
import sys

G = '#71717A'
T = '#0D9488'
TF = 'rgba(13,148,136,0.08)'
F = 'Noto Sans CJK KR, monospace'
DEFS = ('<defs>'
        '<marker id="ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
        '<path d="M0,0 L10,5 L0,10 z" fill="#71717A"/></marker>'
        '<marker id="at" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
        '<path d="M0,0 L10,5 L0,10 z" fill="#0D9488"/></marker></defs>')


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def _op(op):
    return f' opacity="{op}"' if op else ''


def write_svg(path, w, h, items):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
         + DEFS + '\n' + '\n'.join(items) + '\n</svg>\n')
    with open(path, 'w') as f:
        f.write(s)


def group(items, dx=0, dy=0):
    """items 를 통째로 옮긴다. 제목을 위에 얹을 때 아래 그림을 내리는 데 썼다."""
    return [f'<g transform="translate({dx},{dy})">'] + items + ['</g>']


# ---------- 기본 조각 ----------
def t(x, y, s, size=12.5, c=G, anchor='start', bold=False, op=None):
    a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
    b = ' font-weight="bold"' if bold else ''
    return f'<text x="{x}" y="{y}"{a} font-size="{size}"{b} fill="{c}"{_op(op)} font-family="{F}">{esc(s)}</text>'


def r(x, y, w, h, teal=False, dash=False, sw=None):
    d = ' stroke-dasharray="6 5"' if dash else ''
    if teal:
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{TF}" stroke="{T}" stroke-width="{sw or 2.5}"{d}/>'
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="none" stroke="{G}" stroke-width="{sw or 2}"{d}/>'


def l(x1, y1, x2, y2, teal=False, arrow=True, dash=False, op=None, sw=None):
    c = T if teal else G
    m = (' marker-end="url(#at)"' if teal else ' marker-end="url(#ag)"') if arrow else ''
    d = ' stroke-dasharray="6 5"' if dash else ''
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" '
            f'stroke-width="{sw or (2.5 if teal else 2)}"{m}{d}{_op(op)}/>')


def path(d, c=G, sw=2, dash=False, fill='none', arrow=False, op=None):
    """곡선 화살표는 'M x,y C ...' 로 넘긴다. c=T 이면 청록 화살촉."""
    da = ' stroke-dasharray="6 5"' if dash else ''
    m = (' marker-end="url(#at)"' if c == T else ' marker-end="url(#ag)"') if arrow else ''
    return (f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" '
            f'stroke-linejoin="round"{da}{m}{_op(op)}/>')


def _sf(teal):
    return (T, TF) if teal else (G, 'none')


# ---------- 아이콘 ----------
def laptop(x, y, w, teal=False):
    """화면 왼쪽 위가 (x, y). 높이는 w*0.62, 받침까지 w*0.68 정도."""
    c, f = _sf(teal)
    h = w * 0.62
    return [f'<rect x="{x}" y="{y}" width="{w}" height="{h:.0f}" rx="10" fill="{f}" stroke="{c}" stroke-width="2"/>',
            path(f'M{x - w * 0.07:.0f},{y + h + w * 0.06:.0f} L{x},{y + h + 2:.0f} L{x + w},{y + h + 2:.0f} '
                 f'L{x + w * 1.07:.0f},{y + h + w * 0.06:.0f} Z', c=c)]


def window(x, y, w, h, teal=False, dash=False, op=None):
    """앱 창. 위 16px 이 제목 줄(점 세 개). dash=True 면 사라진 창(점선 테두리만)."""
    c, f = _sf(teal)
    d = ' stroke-dasharray="6 5"' if dash else ''
    it = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{f}" stroke="{c}" stroke-width="2"{d}{_op(op)}/>']
    if not dash:
        it.append(f'<line x1="{x}" y1="{y + 16}" x2="{x + w}" y2="{y + 16}" stroke="{c}" stroke-width="1.5"/>')
        for i in range(3):
            it.append(f'<circle cx="{x + 10 + i * 9}" cy="{y + 8}" r="2.4" fill="{G}"/>')
    return it


def server(x, y, w=46, teal=True, n=3, dash=False, op=None):
    """서버 랙. 칸 n 개, 높이 12+(n-1)*15. dash=True 면 사라진 서버."""
    if dash:
        return [f'<rect x="{x}" y="{y}" width="{w}" height="{12 + (n - 1) * 15}" rx="4" fill="none" '
                f'stroke="{G}" stroke-width="1.6" stroke-dasharray="6 5"{_op(op)}/>']
    c, f = _sf(teal)
    it = []
    for i in range(n):
        yy = y + i * 15
        it += [f'<rect x="{x}" y="{yy}" width="{w}" height="12" rx="3" fill="{f}" stroke="{c}" stroke-width="1.8"/>',
               f'<circle cx="{x + w - 8}" cy="{yy + 6}" r="2" fill="{c}"/>',
               f'<line x1="{x + 6}" y1="{yy + 6}" x2="{x + w - 18}" y2="{yy + 6}" stroke="{c}" stroke-width="1.4"/>']
    return it


def cloud(cx, cy, s=1.0, teal=True):
    """가운데 (cx, cy). s=1 이면 가로 약 280, 위로 75, 아래로 40."""
    c, f = _sf(teal)
    p = lambda x, y: f'{cx + x * s:.1f},{cy + y * s:.1f}'
    d = (f'M{p(-95, 40)} C{p(-140, 40)} {p(-140, -20)} {p(-90, -15)} C{p(-85, -60)} {p(-20, -70)} {p(0, -35)} '
         f'C{p(25, -75)} {p(95, -60)} {p(90, -10)} C{p(140, -10)} {p(140, 40)} {p(95, 40)} Z')
    return [f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="2.2" stroke-linejoin="round"/>']


def chip(cx, cy):
    """모델, CPU 칩. 가운데 (cx, cy), 다리까지 높이 42."""
    it = [f'<rect x="{cx - 20}" y="{cy - 15}" width="40" height="30" rx="4" fill="none" stroke="{G}" stroke-width="1.8"/>',
          f'<rect x="{cx - 8}" y="{cy - 6}" width="16" height="12" rx="2" fill="none" stroke="{G}" stroke-width="1.4"/>']
    for k in range(4):
        xx = cx - 14 + k * 9.3
        it += [f'<line x1="{xx:.1f}" y1="{cy - 15}" x2="{xx:.1f}" y2="{cy - 21}" stroke="{G}" stroke-width="1.4"/>',
               f'<line x1="{xx:.1f}" y1="{cy + 15}" x2="{xx:.1f}" y2="{cy + 21}" stroke="{G}" stroke-width="1.4"/>']
    return it


def usb_plug(x, y, teal=True):
    """USB-C 플러그. 몸통 왼쪽 위가 (x, y), 끝은 x+80, 가운데 높이 y+18."""
    c, f = _sf(teal)
    return [f'<rect x="{x}" y="{y}" width="46" height="36" rx="8" fill="{f}" stroke="{c}" stroke-width="2.2"/>',
            f'<rect x="{x + 46}" y="{y + 6}" width="34" height="24" rx="12" fill="{f}" stroke="{c}" stroke-width="2.2"/>',
            f'<line x1="{x + 54}" y1="{y + 18}" x2="{x + 72}" y2="{y + 18}" stroke="{c}" stroke-width="2.2" stroke-linecap="round"/>']


def socket(x, y, teal=False):
    """창 가장자리에 붙는 소켓(30x22)."""
    return [f'<rect x="{x}" y="{y}" width="30" height="22" rx="11" fill="none" stroke="{T if teal else G}" stroke-width="2.2"/>']


def package(x, y, s, teal=False, opened=False):
    """택배 상자. 너비 s, 높이 s*0.8. opened=True 면 뚜껑이 벌어진다."""
    c = T if teal else G
    h = s * 0.8
    it = [f'<rect x="{x}" y="{y}" width="{s}" height="{h:.0f}" rx="6" fill="{TF if teal else "none"}" stroke="{c}" stroke-width="2"/>',
          f'<line x1="{x + s / 2}" y1="{y}" x2="{x + s / 2}" y2="{y + h:.0f}" stroke="{c}" stroke-width="1.8" stroke-dasharray="4 4"/>']
    if opened:
        it += [path(f'M{x},{y} L{x - 14},{y - 20}', c=c), path(f'M{x + s},{y} L{x + s + 14},{y - 20}', c=c)]
    else:
        it += [f'<line x1="{x}" y1="{y + s * 0.25}" x2="{x + s}" y2="{y + s * 0.25}" stroke="{c}" stroke-width="1.8"/>']
    return it


def file_icon(x, y):
    """문서 파일 36x44."""
    return [path(f'M{x},{y} L{x + 26},{y} L{x + 36},{y + 10} L{x + 36},{y + 44} L{x},{y + 44} Z'),
            path(f'M{x + 26},{y} L{x + 26},{y + 10} L{x + 36},{y + 10}', sw=1.6),
            f'<line x1="{x + 7}" y1="{y + 22}" x2="{x + 29}" y2="{y + 22}" stroke="{G}" stroke-width="1.5"/>',
            f'<line x1="{x + 7}" y1="{y + 31}" x2="{x + 29}" y2="{y + 31}" stroke="{G}" stroke-width="1.5"/>']


def key_icon(x, y):
    """열쇠 46x32 (키, 비밀 값)."""
    return [f'<circle cx="{x + 11}" cy="{y + 22}" r="10" fill="none" stroke="{G}" stroke-width="2"/>',
            path(f'M{x + 21},{y + 22} L{x + 46},{y + 22} M{x + 38},{y + 22} L{x + 38},{y + 30} M{x + 44},{y + 22} L{x + 44},{y + 28}')]


def globe(x, y):
    """지구본 44x44 (네트워크, 인터넷)."""
    return [f'<circle cx="{x + 22}" cy="{y + 22}" r="21" fill="none" stroke="{G}" stroke-width="2"/>',
            f'<ellipse cx="{x + 22}" cy="{y + 22}" rx="9" ry="21" fill="none" stroke="{G}" stroke-width="1.6"/>',
            f'<line x1="{x + 1}" y1="{y + 22}" x2="{x + 43}" y2="{y + 22}" stroke="{G}" stroke-width="1.6"/>']


# ---------- 움직이는 그림 ----------
def make_webp(png_paths, out, durations):
    """check_svg.py 로 만든 프레임 PNG 들을 움직이는 WebP 하나로 묶는다.
    durations 는 프레임마다 ms (마지막 프레임은 길게 두면 읽기 좋다). 무손실, 무한 반복, 투명 유지."""
    from PIL import Image
    fr = [Image.open(p).convert('RGBA') for p in png_paths]
    fr[0].save(out, save_all=True, append_images=fr[1:], duration=list(durations), loop=0,
               lossless=True, quality=100, method=6)
    im = Image.open(out)
    return im.n_frames, im.size


if __name__ == '__main__' and len(sys.argv) == 3 and sys.argv[1] == '--gallery':
    it = []
    it += laptop(30, 30, 110) + [t(85, 130, 'laptop', 12, anchor='middle')]
    it += window(180, 30, 110, 60) + [t(235, 130, 'window', 12, anchor='middle')]
    it += server(330, 40) + [t(353, 130, 'server', 12, anchor='middle')]
    it += cloud(510, 75, 0.45) + [t(510, 130, 'cloud', 12, anchor='middle')]
    it += chip(650, 60) + [t(650, 130, 'chip', 12, anchor='middle')]
    it += usb_plug(30, 170) + [t(70, 240, 'usb_plug', 12, anchor='middle')]
    it += socket(160, 177) + [t(175, 240, 'socket', 12, anchor='middle')]
    it += package(230, 170, 60) + [t(260, 240, 'package', 12, anchor='middle')]
    it += package(340, 178, 50, teal=True, opened=True) + [t(365, 245, 'package(opened=True)', 11.5, anchor='middle')]
    it += file_icon(450, 170) + [t(468, 240, 'file_icon', 12, anchor='middle')]
    it += key_icon(540, 165) + [t(563, 240, 'key_icon', 12, anchor='middle')]
    it += globe(640, 170) + [t(662, 240, 'globe', 12, anchor='middle')]
    write_svg(sys.argv[2], 760, 262, it)
