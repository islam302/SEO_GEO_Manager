import pathlib
H=pathlib.Path(__file__).resolve().parent; OUT=H.parent
BASE='''<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Readex+Pro:wght@300;400;500;600;700&display=block" rel="stylesheet">
<style>*{box-sizing:border-box;margin:0}html,body{width:2100px;height:350px;overflow:hidden}
body{font-family:"Readex Pro";position:relative}.t{position:absolute;right:130px;top:0;height:350px;display:flex;flex-direction:column;justify-content:center;gap:16px;z-index:3}
h1{font-weight:600;line-height:1.3;white-space:nowrap}p{white-space:nowrap}svg{position:absolute;inset:0;z-index:1}%s</style><body>%s</body></html>'''
IC={ # 24px line icons
'sales':'<path d="M4 5h2l2 10h10l2-7H7"/><circle cx="9.5" cy="19" r="1.4"/><circle cx="16.5" cy="19" r="1.4"/>',
'stock':'<path d="M4 8l8-4 8 4v8l-8 4-8-4z"/><path d="M4 8l8 4 8-4M12 12v8"/>',
'buy':'<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 9h6M9 13h6M9 17h3"/>',
'acc':'<path d="M5 20V11M12 20V5M19 20v-6"/>',
'crm':'<circle cx="12" cy="8.5" r="3.5"/><path d="M5 20c.8-4 3.5-5.5 7-5.5s6.200 1.500 7 5.500"/>'}
def node(x,y,k,label,fill,stroke,txt,r=43):
    return f'''<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>
<g transform="translate({x-21},{y-21}) scale(1.75)" fill="none" stroke="{txt}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{IC[k]}</g>
<text x="{x}" y="{y+r+31}" text-anchor="middle" font-family="Readex Pro" font-size="22" font-weight="400" fill="{txt}" direction="rtl">{label}</text>'''
# 1: five departments joined into one line
xs=[430,552,674,796,918]; ks=['crm','acc','buy','stock','sales']; ls=['العملاء','الحسابات','المشتريات','المخازن','المبيعات']
ys=[150,150,150,150,150]
A_css='''body{background:linear-gradient(100deg,#171B49 0%,#12326f 55%,#01519B 100%);color:#fff}h1{font-size:64px}h1 b{font-weight:700;color:#49DCFB}p{font-size:34px;font-weight:300;color:#d5e6f7}'''
A='''<svg viewBox="0 0 2100 350"><defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="300" y1="0" x2="1010" y2="0"><stop offset="0" stop-color="#49DCFB" stop-opacity="0"/><stop offset=".25" stop-color="#49DCFB"/><stop offset="1" stop-color="#49DCFB"/></linearGradient></defs>
<path d="M300 150H1010" stroke="url(#g)" stroke-width="3" fill="none"/>'''+'<circle cx="1010" cy="150" r="8" fill="#49DCFB"/>'+''.join(node(x,y,k,l,'#17336f','#49DCFB','#ffffff') for x,y,k,l in zip(xs,ys,ks,ls))+'''</svg>
<div class="t"><h1>شغل شركتك كله في <b>نظام واحد</b></h1><p>أنظمة ERP وCRM مبنية على طريقة شغلك</p></div>'''
# 2: light, tagline, scattered pieces becoming an ordered grid
import random; random.seed(7)
sq=[]
for c in range(9):
    for r in range(4):
        order=c/8; x0=430+c*64; y0=57+r*62; j=(1-order)
        x=x0+random.uniform(-26,26)*j; y=y0+random.uniform(-30,30)*j; a=random.uniform(-38,38)*j
        col=['#c9d8ea','#9fc3e6','#01519B','#49DCFB','#171B49'][random.choice([0,0,1,1,2,3,4])] 
        sq.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="48" height="48" rx="11" fill="{col}" transform="rotate({a:.0f} {x+24:.0f} {y+24:.0f})"/>')
B_css='''body{background:linear-gradient(100deg,#eef4fa,#ffffff);color:#171B49}h1{font-size:62px}h1 b{color:#01519B;font-weight:700}p{font-size:34px;color:#44507a;font-weight:400}'''
B='<svg viewBox="0 0 2100 350">'+''.join(sq)+'</svg><div class="t"><h1>من شيتات متفرقة لـ<b>نظام واحد</b></h1><p>أنظمة ERP وCRM مخصصة للشركات</p></div>'
# 3: tagline only, big plus signs from the logo name
C_css='''body{background:#171B49;color:#fff}h1{font-size:74px;font-weight:600}h1 b{color:#49DCFB;font-weight:700}p{font-size:34px;font-weight:300;color:#c7d5ee}'''
def plus(x,y,s,w,c,o): return f'<path d="M{x-s} {y}H{x+s}M{x} {y-s}V{y+s}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" opacity="{o}"/>'
C='<svg viewBox="0 0 2100 350"><defs><radialGradient id="r" cx=".38" cy=".5" r=".5"><stop offset="0" stop-color="#01519B" stop-opacity=".85"/><stop offset="1" stop-color="#01519B" stop-opacity="0"/></radialGradient></defs><rect width="2100" height="350" fill="url(#r)"/>'+plus(620,175,92,34,'#49DCFB',1)+plus(860,175,92,34,'#ffffff',.95)+'</svg><div class="t"><h1>ما يُبنى <b>بإتقان</b> يدوم</h1><p>أنظمة ERP وCRM مخصصة للشركات</p></div>'
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':2100,'height':350},device_scale_factor=2)
    for n,css,body in [('cover-1-one-system',A_css,A),('cover-2-sheets-to-system',B_css,B),('cover-3-tagline',C_css,C)]:
        f=H/f'{n}.html'; f.write_text(BASE%(css,body),encoding='utf-8')
        pg.goto(f.as_uri(),wait_until='load',timeout=20000); pg.evaluate('document.fonts.ready')
        print(n,pg.evaluate("document.fonts.check('600 60px \\'Readex Pro\\'')"),pg.evaluate("(()=>{const r=document.querySelector('.t').getBoundingClientRect();return [r.left,r.right]})()"))
        pg.screenshot(path=str(OUT/f'{n}.png'))
    br.close()
from PIL import Image, ImageDraw
W=1400; m=Image.new('RGB',(W,3*330),'#f3f2ef'); d=ImageDraw.Draw(m)
lg=Image.new('RGB',(130,130),'#171B49'); k=Image.open(H.parents[4]/'frontend/public/brand/etqan-mark.png').convert('RGBA'); k.thumbnail((90,90)); lg.paste(k,(65-k.width//2,65-k.height//2),k)
for i,n in enumerate(['cover-1-one-system','cover-2-sheets-to-system','cover-3-tagline']):
    c=Image.open(OUT/f'{n}.png').convert('RGB'); print(c.size); c=c.resize((W-40,round((W-40)*c.height/c.width)),Image.LANCZOS)
    m.paste(c,(20,20+i*330)); m.paste(lg,(50,20+i*330+c.height-75))
m.save(OUT/'_preview.png')
