import pathlib, math, base64
H=pathlib.Path(__file__).resolve().parent; OUT=H.parent
BR=pathlib.Path('D:/CODING/Etqan/etqan_profolio/frontend/public/brand')
b64=lambda n:'data:image/png;base64,'+base64.b64encode((BR/n).read_bytes()).decode()
LW,LD=b64('etqan-logo-white.png'),b64('etqan-logo.png')
N,B,C,T='#171B49','#01519B','#49DCFB','#1F93C4'
F='font-family="Readex Pro"'
def txt(x,y,s,size,fill,w=500,a='middle',extra=''): return f'<text x="{x}" y="{y}" {F} font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{a}" direction="rtl" {extra}>{s}</text>'
def box(x,y,s,face,top,tape,o=1):
    return f'<g opacity="{o}"><rect x="{x}" y="{y}" width="{s}" height="{s*.82}" rx="10" fill="{face}"/><rect x="{x}" y="{y}" width="{s}" height="{s*.2}" rx="8" fill="{top}"/><rect x="{x+s*.4}" y="{y}" width="{s*.2}" height="{s*.38}" fill="{tape}"/><rect x="{x+s*.1}" y="{y+s*.62}" width="{s*.28}" height="{s*.07}" rx="3" fill="{tape}" opacity=".8"/></g>'
# 1 shelf: 8 real boxes, 2 sold but missing
s=[]
for r in range(2):
    y=560+r*290
    for c in range(5):
        x=829-c*174
        if r==1 and c>2: s.append(f'<rect x="{x}" y="{y}" width="150" height="123" rx="10" fill="#fff4dd" stroke="#F5A623" stroke-width="5" stroke-dasharray="14 11"/>'+txt(x+75,y+84,'؟',62,'#D98200',700))
        else: s.append(box(x,y,150,[T,B,'#4FC1E6'][(r+c)%3],[B,N,T][(r+c)%3],'#fff'))
    s.append(f'<rect x="20" y="{y+123}" width="1040" height="20" rx="6" fill="{N}"/>')
s.append(f'<rect x="60" y="470" width="18" height="640" fill="{N}"/><rect x="1002" y="470" width="18" height="640" fill="{N}"/>')
s.append(f'<path d="M335 1020v28H170v-28" fill="none" stroke="#D98200" stroke-width="0"/>')
s.append(txt(730,1048,'موجودين',36,B,600)+txt(295,1048,'اتباعوا ومش موجودين',34,'#B86E00',600))
P1=('light','اتباع 10<br>والموجود <b>8</b>',''.join(s))
# 2 clock with 4-hour wedge made of sheet cells
cx,cy,R=540,790,340
def pt(h,r): a=math.radians(h*30-90); return cx+r*math.cos(a),cy+r*math.sin(a)
x0,y0=pt(9,R-26); x1,y1=pt(1,R-26)
g=''.join(f'<path d="M{x} {cy-R}V{cy+R}" stroke="{N}" stroke-width="3"/>' for x in range(cx-R,cx+R,68))+''.join(f'<path d="M{cx-R} {y}H{cx+R}" stroke="{N}" stroke-width="3"/>' for y in range(cy-R,cy+R,44))
tk=''.join(f'<path d="M{pt(h,R-28)[0]:.1f} {pt(h,R-28)[1]:.1f}L{pt(h,R-(66 if h%3==0 else 50))[0]:.1f} {pt(h,R-(66 if h%3==0 else 50))[1]:.1f}" stroke="#fff" stroke-width="{10 if h%3==0 else 6}" stroke-linecap="round"/>' for h in range(12))
h9,h1=pt(9,R-26),pt(1,205); m=pt(12,265)
P2=('dark','<b>4 ساعات</b> في اليوم<br>تسجيل بس',f'''<defs><clipPath id="w"><path d="M{cx} {cy}L{x0:.1f} {y0:.1f}A{R-26} {R-26} 0 0 1 {x1:.1f} {y1:.1f}Z"/></clipPath></defs>
<circle cx="{cx}" cy="{cy}" r="{R}" fill="#20306b" stroke="#fff" stroke-width="16"/><g clip-path="url(#w)"><rect x="{cx-R}" y="{cy-R}" width="{2*R}" height="{2*R}" fill="{C}"/>{g}</g>{tk}
<path d="M{cx} {cy}L{h1[0]:.1f} {h1[1]:.1f}" stroke="#fff" stroke-width="20" stroke-linecap="round"/><path d="M{cx} {cy}L{m[0]:.1f} {m[1]:.1f}" stroke="#fff" stroke-width="12" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="22" fill="#fff"/>'''+txt(540,1205,'40 أوردر × مرتين × 3 دقايق',40,'#fff',500))
# 3 signpost
def sign(x,y,w,dirn,fill,q,k,tc):
    h=170; t=70
    p=f'M{x} {y}H{x+w-t}L{x+w} {y+h/2}L{x+w-t} {y+h}H{x}Z' if dirn>0 else f'M{x+w} {y}H{x+t}L{x} {y+h/2}L{x+t} {y+h}H{x+w}Z'
    mx=x+w/2+(-18 if dirn>0 else 18)
    return f'<path d="{p}" fill="{fill}" stroke="{fill}" stroke-width="16" stroke-linejoin="round"/>'+txt(mx,y+78,q,50,tc,600)+f'<text x="{mx}" y="{y+142}" {F} font-size="42" font-weight="700" fill="{tc}" text-anchor="middle" opacity=".85">{k}</text>'
P3=('sky','أنهي سؤال<br><b>بيتكرر</b> عندك؟',f'''<path d="M0 1130C250 1060 420 1090 540 1090S860 1060 1080 1130V1350H0Z" fill="{B}"/><path d="M500 1350C520 1230 530 1160 540 1095C400 1140 190 1150 0 1190V1260C200 1240 350 1250 400 1350Z" fill="#dff3fb" opacity=".0"/>
<rect x="522" y="420" width="36" height="700" rx="14" fill="{N}"/><circle cx="540" cy="418" r="30" fill="{N}"/><ellipse cx="540" cy="1118" rx="110" ry="20" fill="{N}" opacity=".45"/>'''+sign(400,500,590,1,N,'عندي كام قطعة؟','ERP','#fff')+sign(90,760,590,-1,'#ffffff','العميل وصل لفين؟','CRM',N))
# 4 ledger + receipt into one folder
rows=''.join(f'<rect x="0" y="{70+i*52}" width="250" height="4" fill="#cfdcea"/><circle cx="225" cy="{48+i*52}" r="13" fill="{T}"/>'+''.join(f'<path d="M{20+j*46} {48+i*52}l8 9 15-17" fill="none" stroke="{B if (i+j)%4 else "#b9cbdc"}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>' for j in range(4)) for i in range(6))
P4=('dark','الحضور والدفع<br>في <b>ملف واحد</b>',f'''<path d="M180 690h250l60 70h410q30 0 30 30v350H150V720q0-30 30-30z" fill="#0f79b5"/>
<g transform="translate(560 460) rotate(9)"><rect x="-30" y="-20" width="310" height="520" rx="16" fill="#fff"/><rect x="-30" y="-20" width="310" height="0" fill="{B}"/>{rows}</g>
<g transform="translate(215 510) rotate(-8)"><path d="M0 0H250V480l-25-20-25 20-25-20-25 20-25-20-25 20-25-20-25 20-25-20-25 20Z" fill="#eaf6fc"/>{txt(125,62,'إيصال دفع',36,N,600)}<path d="M30 95H220" stroke="{N}" stroke-width="4" stroke-dasharray="10 8"/><rect x="90" y="125" width="130" height="14" rx="7" fill="#a9c9dd"/><rect x="60" y="160" width="160" height="14" rx="7" fill="#a9c9dd"/></g>
<path d="M120 850H960L920 1165q-4 25-30 25H190q-26 0-30-25Z" fill="{C}"/><rect x="330" y="930" width="420" height="120" rx="18" fill="#fff"/>'''+txt(540,1008,'ملف الطالب',52,N,700))
# 5 contact card with no number, thread to a record
P5=('light','عميل كلمك<br><b>من غير رقم</b>',f'''<path d="M820 800C1010 900 960 1010 700 1000S330 960 300 1060" fill="none" stroke="{T}" stroke-width="7" stroke-dasharray="4 18" stroke-linecap="round"/>
<rect x="150" y="440" width="780" height="400" rx="40" fill="{N}"/><circle cx="765" cy="600" r="88" fill="{C}"/><circle cx="765" cy="575" r="32" fill="{N}"/><path d="M707 656c8-40 30-54 58-54s50 14 58 54" fill="{N}"/>
<text x="640" y="592" {F} font-size="46" font-weight="600" fill="#fff" text-anchor="end" style="direction:ltr">@username</text>{txt(640,645,'اسم المستخدم',32,'#a9c3e6',400,'start')}
<rect x="205" y="715" width="670" height="85" rx="20" fill="none" stroke="#F5A623" stroke-width="5" stroke-dasharray="16 12"/>{txt(840,770,'رقم التليفون',34,'#FFD48A',500,'start')}{txt(265,778,'؟',52,'#F5A623',700)}
<g><rect x="130" y="1040" width="480" height="150" rx="26" fill="#fff" stroke="{T}" stroke-width="5"/>{txt(570,1105,'سجل العميل',40,N,700,'start')}{txt(570,1158,'كود خاص بيه',32,'#44507a',400,'start')}<circle cx="205" cy="1115" r="38" fill="{T}"/><path d="M187 1116l13 14 25-28" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></g>''')
BG={'light':('linear-gradient(160deg,#ffffff,#dfeefa)',N,B,LD),'dark':(f'radial-gradient(circle at 85% 8%,#1f6fa8 0,#12326f 34%,{N} 78%)','#fff',C,LW),'sky':(f'linear-gradient(180deg,#4FC1E6,#c9efff 80%)',N,B,LW)}
NOTE={'p11':1,'p12':1}
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':1080,'height':1350})
    for n,(bg,h,svg) in zip(['p11','p12','p13','p14','p15'],[P1,P2,P3,P4,P5]):
        g,c,hi,logo=BG[bg]
        html=f'''<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Readex+Pro:wght@300;400;500;600;700&display=block" rel="stylesheet"><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;background:{g};font-family:"Readex Pro";position:relative}}h1{{position:absolute;top:80px;right:80px;font-size:104px;line-height:1.32;font-weight:600;color:{c};z-index:2;white-space:nowrap}}h1 b{{color:{hi};font-weight:700}}svg{{position:absolute;inset:0}}img{{position:absolute;left:70px;bottom:52px;height:56px;z-index:3}}p{{position:absolute;right:80px;bottom:60px;font-size:30px;color:{c};opacity:.8;z-index:3}}</style><body><h1>{h}</h1><svg viewBox="0 0 1080 1350" width="1080" height="1350">{svg}</svg><img src="{logo}">{'<p>أرقام للتوضيح</p>' if n in NOTE else ''}</body></html>'''
        pg.set_content(html,wait_until='load'); pg.evaluate('document.fonts.ready')
        r=pg.evaluate("(()=>{const r=document.querySelector('h1').getBoundingClientRect();return [r.left,r.bottom]})()"); print(n,r,pg.evaluate("document.fonts.check('600 60px \\'Readex Pro\\'')"))
        pg.screenshot(path=str(OUT/f'{n}.png'))
    br.close()
from PIL import Image
m=Image.new('RGB',(5*440,550),'#888')
for i,n in enumerate(['p11','p12','p13','p14','p15']): m.paste(Image.open(OUT/f'{n}.png').convert('RGB').resize((432,540)),(i*440+4,5))
m.save(H/'_sheet.png')
