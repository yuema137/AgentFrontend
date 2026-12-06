# /// script
# requires-python = ">=3.12"
# dependencies = ["pillow>=10", "cairosvg>=2.7"]
# ///
"""Build bilingual SVGs and inspectable PNG previews. See docs/figures/BUILD.md."""
from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import ImageFont

HERE = Path(__file__).resolve().parent
W, H = 960, 680
NAVY, LINE = '#2E2A4F', '#C9C6D9'
PAIRS = [('#3F8A8C', '#E1EFEF'), ('#B17C20', '#FDF0D3'), ('#69618F', '#E9E7F2')]
PREVIEWS = Path(tempfile.gettempdir()) / 'agentfrontend-figure-previews'


def font_path(family: str, bold: bool) -> str:
    pattern = family + (':style=Bold' if bold else ':style=Regular')
    result = subprocess.check_output(['fc-match', '-f', '%{file}', pattern], text=True)
    if not Path(result).is_file():
        raise RuntimeError(f'Install a local {family} font before building figures.')
    return result


def build(spec: dict, previews: bool) -> None:
    zh = spec['lang'] == 'zh-CN'
    family = 'Noto Sans CJK SC' if zh else 'DejaVu Sans'
    regular, bold = font_path(family, False), font_path(family, True)
    if zh and 'NotoSansCJK' not in Path(regular).name:
        raise RuntimeError('Noto Sans CJK SC is required for reliable Chinese measurement.')
    fonts = {False: regular, True: bold}
    shapes, texts, paths = [], [], []
    body = []

    def box(ident, x, y, w, h, fill, stroke=LINE):
        shapes.append((ident, x, y, x+w, y+h))
        body.append(f'<rect id="{ident}" x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')

    def text(value, x, y, size=22, weight=False, holder=None, color=NAVY):
        font = ImageFont.truetype(fonts[weight], size)
        left, top, right, bottom = font.getbbox(value, anchor='ls')
        width = font.getlength(value)
        bounds = (x-width/2, y+top, x+width/2, y+bottom)
        texts.append((value, bounds, holder, size))
        body.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="{700 if weight else 400}" fill="{color}">{escape(value)}</text>')

    def path(points, arrow=False):
        paths.append(points)
        commands = 'M '+' L '.join(f'{x},{y}' for x,y in points)
        end=' marker-end="url(#arrow)"' if arrow else ''
        body.append(f'<path d="{commands}" fill="none" stroke="{NAVY}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"{end}/>')

    # Reading order: reader, three alternatives, one reader-perspective check.
    box('reader', 210, 44, 540, 108, '#F7F6FB')
    text(spec['reader_title'],480,86,28,True,'reader')
    text(spec['reader_body'],480,121,22,False,'reader')
    path([(480,164),(480,192)])
    path([(173,192),(787,192)])
    for cx in [173,480,787]:path([(cx,192),(cx,226)],True)
    for i,module in enumerate(spec['modules']):
        x=40+i*307;cx=x+133;accent,tint=PAIRS[i]
        ident=f'module-{i+1}'
        box(ident,x,240,266,210,tint)
        # Simple original line icons: book, input/output brackets, interface.
        if i==0:
            body.append(f'<path d="M{cx-20},275 Q{cx-10},270 {cx},277 Q{cx+10},270 {cx+20},275 V298 Q{cx+10},293 {cx},300 Q{cx-10},293 {cx-20},298 Z M{cx},277 V300" fill="none" stroke="{accent}" stroke-width="2.5" stroke-linejoin="round"/>')
        elif i==1:
            body.append(f'<path d="M{cx-12},275 L{cx-23},287 L{cx-12},299 M{cx+12},275 L{cx+23},287 L{cx+12},299 M{cx+6},273 L{cx-6},301" fill="none" stroke="{accent}" stroke-width="2.5" stroke-linejoin="round"/>')
        else:
            body.append(f'<rect x="{cx-24}" y="274" width="48" height="28" rx="4" fill="none" stroke="{accent}" stroke-width="2.5"/><path d="M{cx-24},283 H{cx+24} M{cx-10},283 V302" fill="none" stroke="{accent}" stroke-width="2.5"/>')
        text(module['title'],cx,333,25,True,ident)
        text(module['skill'],cx,368,22,False,ident)
        text(module['lines'][0],cx,405,22,False,ident)
        text(module['lines'][1],cx,432,22,False,ident)
    # A shared final check, not module-to-module dependencies.
    for cx in [173,480,787]:path([(cx,464),(cx,494)])
    path([(173,494),(787,494)])
    path([(480,494),(480,521)],True)
    box('check',180,535,600,100,'#F7F6FB')
    text(spec['check_title'],480,575,26,True,'check')
    text(spec['check_body'],480,611,22,False,'check')

    errors=[]
    for i,(ident,a,b,c,d) in enumerate(shapes):
        if not(40<=a<c<=W-40 and 40<=b<d<=H-40):errors.append(f'card outside margins: {ident}')
        for other,e,f,g,h in shapes[i+1:]:
            if a<g and e<c and b<h and f<d:errors.append(f'overlapping cards: {ident} / {other}')
    holders={ident:(x0,y0,x1,y1) for ident,x0,y0,x1,y1 in shapes}
    for value,(x0,y0,x1,y1),holder,size in texts:
        if size*600/W<13:errors.append(f'text too small at 600px: {value}')
        if not (40<=x0<x1<=W-40 and 40<=y0<y1<=H-40):errors.append(f'text outside margins: {value}')
        if holder:
            a,b,c,d=holders[holder]
            if not(a+12<=x0 and b+12<=y0 and x1<=c-12 and y1<=d-12):errors.append(f'text outside card padding: {value}')
    for i,(value,a,_,_) in enumerate(texts):
        for other,b,_,_ in texts[i+1:]:
            if a[0]<b[2]+2 and b[0]<a[2]+2 and a[1]<b[3]+2 and b[1]<a[3]+2:errors.append(f'overlapping text: {value} / {other}')
    for points in paths:
        for (x0,y0),(x1,y1) in zip(points,points[1:]):
            for _,a,b,c,d in shapes:
                if x0==x1 and a<x0<c and max(min(y0,y1),b)<min(max(y0,y1),d):errors.append('connector crosses card')
                if y0==y1 and b<y0<d and max(min(x0,x1),a)<min(max(x0,x1),c):errors.append('connector crosses card')
    if errors:raise ValueError('\n'.join(errors))
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title description" xml:lang="{spec["lang"]}">\n'
         f'<title id="title">{escape(spec["title"])}</title><desc id="description">{escape(spec["description"])}</desc>\n'
         f'<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{NAVY}"/></marker></defs>\n'
         f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>\n<g font-family="{family}, sans-serif">\n'+'\n'.join(body)+'\n</g>\n</svg>\n')
    out=HERE/'out'/f'overview.{spec["lang"]}.svg';out.parent.mkdir(exist_ok=True)
    out.write_text(svg)
    print(f'{out.name}: layout PASS; smallest text 20.17px at 880px / 13.75px at 600px')
    if previews:
        import cairosvg
        PREVIEWS.mkdir(exist_ok=True)
        for width in [960,880,600]:
            target=PREVIEWS/f'overview.{spec["lang"]}-{width}px.png'
            cairosvg.svg2png(bytestring=svg.encode(),write_to=str(target),output_width=width,output_height=H*width/W)
            print(target)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--no-preview',action='store_true')
    args=parser.parse_args()
    for spec in sorted((HERE/'specs').glob('*.json')):build(json.loads(spec.read_text()),not args.no_preview)
