"""Satz-Karussell (1080x1350): Cover mit Ziegen-Illustration + Slides mit je einem Satz.
Nutzung: python3 tools/satz.py specs/<name>.json
Spec: {"name","start","cover":{"label","headline"},"slides":[[satz_html, pal],...],"cta":{"headline","body"}}
satz_html: <i> = kursives Serif-Akzentwort, <br> Zeilenumbruch. pal: BL|BS|NV|LB. Ziege ist eigene Illustration (kein Fremdbild)."""
import sys, json, pathlib
ROOT=pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'tools'))
from topo import slide_paths
from playwright.sync_api import sync_playwright
PAL=dict(
 BL=dict(bg="#2D5AAA",fg="#FFFFFF",ac="#F8EEE8",c1="rgba(255,255,255,0.28)",c2="rgba(255,255,255,0.14)"),
 BS=dict(bg="#F8EEE8",fg="#2D5AAA",ac="#2D5AAA",c1="#FFFFFF",c2="rgba(255,255,255,0.6)"),
 NV=dict(bg="#1B3470",fg="#FFFFFF",ac="#DCE6F5",c1="rgba(220,230,245,0.30)",c2="rgba(220,230,245,0.14)"),
 LB=dict(bg="#DCE6F5",fg="#1B3470",ac="#2D5AAA",c1="#FFFFFF",c2="rgba(255,255,255,0.6)"))
SERIF="font-family:'Libre Baskerville',Georgia,'DejaVu Serif',serif;font-style:italic;font-weight:400;"
def goat(x,y,s,flip=False,body="#F8EEE8",shade="#DCE6F5",dark="#1B3470"):
    sx=-s if flip else s
    return f'''<g transform="translate({x},{y}) scale({sx},{s})">
<path d="M58 78 L38 40 L66 66 Z" fill="{body}"/>
<rect x="150" y="100" width="17" height="112" rx="7" fill="{shade}"/><rect x="48" y="100" width="17" height="112" rx="7" fill="{shade}"/>
<ellipse cx="125" cy="98" rx="98" ry="52" fill="{body}"/>
<path d="M40 112 Q125 160 205 112 Q195 150 125 150 Q55 150 40 112Z" fill="{shade}" opacity=".8"/>
<rect x="176" y="100" width="17" height="114" rx="7" fill="{body}"/><rect x="74" y="100" width="17" height="114" rx="7" fill="{body}"/>
<rect x="176" y="204" width="17" height="11" rx="4" fill="{dark}"/><rect x="74" y="204" width="17" height="11" rx="4" fill="{dark}"/><rect x="150" y="202" width="17" height="11" rx="4" fill="{dark}"/><rect x="48" y="202" width="17" height="11" rx="4" fill="{dark}"/>
<path d="M190 70 Q214 40 238 30 L262 52 Q232 62 214 100Z" fill="{body}"/>
<ellipse cx="250" cy="48" rx="34" ry="24" transform="rotate(25 250 48)" fill="{body}"/>
<ellipse cx="280" cy="60" rx="12" ry="9" fill="{shade}"/><circle cx="283" cy="58" r="2.6" fill="{dark}"/>
<path d="M258 70 L268 104 L246 76Z" fill="{shade}"/>
<ellipse cx="232" cy="36" rx="16" ry="7" transform="rotate(-30 232 36)" fill="{shade}"/>
<path d="M240 28 C232 -10 196 -34 160 -18 C190 -22 214 -6 222 30Z" fill="{shade}" stroke="{dark}" stroke-width="3" stroke-linejoin="round"/>
<path d="M250 26 C250 -12 222 -44 184 -42 C214 -38 232 -12 238 28Z" fill="{shade}" stroke="{dark}" stroke-width="3" stroke-linejoin="round"/>
<circle cx="256" cy="44" r="3.6" fill="{dark}"/>
</g>'''
def shell(i,n,pal,start,inner,zoom=1.0):
    P=PAL[pal]; s,f=slide_paths(start+i-1)
    svg=f'<svg viewBox="0 0 1080 1350" width="1080" height="1350" style="position:absolute;left:0;top:0;transform:scale({zoom});transform-origin:{(i*37)%100}% {(i*53)%100}%" fill="none" stroke-width="{3/zoom:.2f}" stroke-linecap="round"><path stroke="{P["c1"]}" d="{s}"/><path stroke="{P["c2"]}" d="{f}"/></svg>'
    head=f'<div style="position:absolute;left:96px;right:96px;top:96px;display:flex;justify-content:space-between;font-size:28px;letter-spacing:1px;color:{P["ac"]}"><span>@jens.lovelifenow</span><span>{i} / {n}</span></div>'
    return f'<!doctype html><html lang="de"><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body><div style="position:relative;overflow:hidden;width:1080px;height:1350px;background:{P["bg"]};color:{P["fg"]};font-family:\'Nunito Sans\',\'Inter\',sans-serif"><div style="position:absolute;inset:0">{svg}</div>{head}{inner}</div></body></html>'
def cover(spec,n):
    c=spec['cover']; start=spec['start']
    art=f'''<svg viewBox="0 0 1080 1350" width="1080" height="1350" style="position:absolute;left:0;top:0">
<circle cx="800" cy="720" r="210" fill="#F8EEE8" opacity=".16"/>
<path d="M-40 1350 L-40 980 L170 820 L330 960 L470 880 L640 1040 L820 900 L1120 1060 L1120 1350Z" fill="#DCE6F5" opacity=".22"/>
<path d="M-40 1350 L-40 1120 L120 1020 L300 1130 L420 1090 L600 1200 L760 1120 L1120 1180 L1120 1350Z" fill="#1B3470" opacity=".55"/>
<path d="M330 1350 L430 1010 L470 930 L520 890 L600 880 L640 940 L690 1010 L800 1350Z" fill="#1B3470"/>
<path d="M520 890 L600 880 L640 940 L690 1010 L800 1350 L650 1350 L610 1000Z" fill="#2A4A8E"/>
{goat(380,675,1.0)}
</svg>'''
    inner=f'''{art}<div style="position:absolute;left:96px;right:96px;top:200px"><div style="font-size:34px;font-weight:700;color:#F8EEE8;letter-spacing:2px;margin-bottom:40px">{c['label']}</div><h1 style="margin:0;font-size:92px;line-height:1.08;font-weight:800">{c['headline']}</h1></div>
<div style="position:absolute;left:96px;bottom:84px;font-size:32px;color:#F8EEE8">Weiter wischen →</div>'''
    return shell(1,n,'BL',start,inner)
def text(spec,i,n,sat,pal):
    P=PAL[pal]
    g=goat(760 if i%2 else 270,1088,0.5,flip=bool(i%2),body=P['ac'] if pal in('BS','LB') else '#F8EEE8',shade='#DCE6F5' if pal in('BL','NV') else '#FFFFFF',dark=P['fg'] if pal in('BS','LB') else '#1B3470')
    ground=f'<svg viewBox="0 0 1080 1350" width="1080" height="1350" style="position:absolute;left:0;top:0"><rect x="96" y="1196" width="888" height="4" rx="2" fill="{P["ac"]}" opacity=".55"/>{g}</svg>'
    inner=f'''{ground}<div style="position:absolute;left:96px;right:96px;top:250px;bottom:330px;display:flex;align-items:center"><div style="font-size:84px;line-height:1.2;font-weight:800;letter-spacing:-1px">{sat}</div></div>'''
    inner=inner.replace('<i>',f'<i style="{SERIF}color:{P["ac"] if pal in ("BL","NV") else "#1B3470"}">')
    return shell(i,n,pal,spec['start'],inner,1.15)
def last(spec,i,n):
    c=spec['cta']; P=PAL['NV']
    inner=f'''<div style="position:absolute;left:96px;right:96px;top:250px"><h1 style="margin:0;font-size:84px;line-height:1.15;font-weight:800">{c['headline']}</h1><p style="margin:48px 0 0;font-size:42px;line-height:1.4;font-weight:300">{c['body']}</p></div>
<svg viewBox="0 0 1080 1350" width="1080" height="1350" style="position:absolute;left:0;top:0">{goat(700,950,0.5,flip=True)}</svg>
<div style="position:absolute;left:96px;bottom:96px;border:2px solid #fff;padding:24px 40px;background:#fff;color:#2D5AAA;{SERIF}font-size:32px">@jens.lovelifenow</div>'''
    inner=inner.replace('<i>',f'<i style="{SERIF}color:#DCE6F5">')
    return shell(i,n,'NV',spec['start'],inner,1.15)
spec=json.load(open(sys.argv[1]))
OUT=ROOT/'posts'/spec['name']; OUT.mkdir(parents=True,exist_ok=True)
n=len(spec['slides'])+2
pages=[cover(spec,n)]+[text(spec,i,n,s,p) for i,(s,p) in enumerate(spec['slides'],2)]+[last(spec,n,n)]
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=br.new_page(viewport={'width':1080,'height':1350})
    for i,h in enumerate(pages,1):
        pg.set_content(h); pg.wait_for_timeout(200)
        pg.screenshot(path=str(OUT/f'slide_{i}.png'),clip={'x':0,'y':0,'width':1080,'height':1350})
    br.close()
print('ok',OUT,len(pages))
