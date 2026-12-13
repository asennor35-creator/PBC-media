from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1920,1080
F='/usr/share/fonts/opentype/inter/'
def f(w,s): return ImageFont.truetype(F+{'b':'InterDisplay-Bold.otf','sb':'Inter-SemiBold.otf','m':'Inter-Medium.otf','r':'Inter-Regular.otf','x':'InterDisplay-Black.otf'}[w],s)
NAVY=(11,45,107); GOLD=(232,166,40); WHITE=(255,255,255)
logo=Image.open('/home/claude/pbc-media/brand/logo-pbc-terbaru.png').convert('RGBA')
def logo_w(h):
    lg=logo.copy(); r=h/lg.height; lg=lg.resize((int(lg.width*r),h),Image.LANCZOS)
    a=lg.split()[3]; w=Image.new('RGBA',lg.size,(255,255,255,255)); w.putalpha(a); return w
def bgbase():
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=(int(8+6*t),int(16+14*t),int(34+30*t)))
    glow=Image.new('L',(W,H),0); ImageDraw.Draw(glow).ellipse((360,-200,1560,700),fill=70); glow=glow.filter(ImageFilter.GaussianBlur(180))
    im=Image.composite(Image.new('RGB',(W,H),(30,70,150)),im,glow); return im
SX,SY,SW,SH=272,52,1376,774
def laptop():
    im=bgbase(); d=ImageDraw.Draw(im)
    sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((SX-40,SY+40,SX+SW+40,SY+SH+80),40,fill=160); sh=sh.filter(ImageFilter.GaussianBlur(40))
    im=Image.composite(Image.new('RGB',(W,H),(2,5,12)),im,sh); d=ImageDraw.Draw(im)
    d.rounded_rectangle((SX-20,SY-20,SX+SW+20,SY+SH+22),22,fill=(18,19,22),outline=(70,72,78),width=2)
    d.ellipse((W//2-4,SY-13,W//2+4,SY-5),fill=(45,47,52))
    by=SY+SH+22
    d.polygon([(SX-150,by),(SX+SW+150,by),(SX+SW+120,by+26),(SX-120,by+26)],fill=(176,180,188))
    d.rectangle((SX-150,by,SX+SW+150,by+5),fill=(214,217,222))
    d.rounded_rectangle((W//2-110,by,W//2+110,by+10),6,fill=(150,154,162))
    lg=logo_w(44); im.paste(lg,(56,H-44-40),lg)
    return im
laptop().save('g/bg.png')
CAPY=905
def cap(name,title,sub,step=None,big=False):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    ft=f('b',50 if big else 42); fs=f('m',27)
    x=SX-150
    if step:
        fp=f('sb',22); tw=d.textlength(step,font=fp)
        d.rounded_rectangle((x,CAPY+6,x+tw+28,CAPY+44),9,fill=GOLD); d.text((x+14,CAPY+12),step,font=fp,fill=NAVY); x2=x+tw+46
    else: x2=x
    d.text((x2,CAPY-2+(-6 if big else 0)),title,font=ft,fill=(255,255,255))
    d.text((x,CAPY+70),sub,font=fs,fill=(205,215,235))
    im.save(f'g/{name}.png')
caps=[
('c1','Site check','Podcast room · 4.2 × 3.4 × 2.9 m · ceramic floor · plastered brick walls · gypsum ceiling','STEP 1'),
('c2','Openings & what the client hears','2 windows, 1 door — complaint: echo, the voice lingers','STEP 1'),
('c3','Finish & panel system','Colour palette · Studio series, 50 mm rockwool core · panel model chosen automatically','STEP 2'),
('c4','Analyse the room','One click — echo time, bass and reflections calculated band by band, 125 Hz to 4 kHz','STEP 3'),
('c5','3D plan, every piece coded','P = wall panel · BT = bass trap · C = ceiling cloud — the same codes go on the site drawings','RESULT'),
('c6','See the room before it is built','Rotate the treated room and check colours, layout and the mic position','RESULT'),
('c8','Where the echo comes from','Flutter echo between parallel walls · reflections into the mic · bass build-up in corners','DIAGNOSIS'),
('c9','Panels per wall — and why','Standard package: 12 wall panels · 3 bass traps · 1 ceiling cloud','SOLUTION'),
]
for c in caps: cap(*c)
# big data caption
im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); x=SX-150
fp=f('sb',22); tw=d.textlength('THE DATA',font=fp); d.rounded_rectangle((x,CAPY+6,x+tw+28,CAPY+44),9,fill=GOLD); d.text((x+14,CAPY+12),'THE DATA',font=fp,fill=NAVY)
fb=f('x',64); xx=x+tw+46
d.text((xx,CAPY-18),'Echo time',font=f('b',42),fill=WHITE); xx+=d.textlength('Echo time',font=f('b',42))+28
d.text((xx,CAPY-26),'2.09 s',font=fb,fill=(255,120,110)); xx+=d.textlength('2.09 s',font=fb)+20
d.text((xx,CAPY-26),'→',font=fb,fill=WHITE); xx+=d.textlength('→',font=fb)+20
d.text((xx,CAPY-26),'0.29 s',font=fb,fill=GOLD)
d.text((x,CAPY+70),'About 86% less echo · podcast target 0.20–0.25 s · corner bass now 1.05 s',font=f('m',27),fill=(205,215,235))
im.save('g/c7.png')
# intro / outro
def card(name,lines):
    im=bgbase().convert('RGBA'); d=ImageDraw.Draw(im)
    lg=logo_w(96); im.paste(lg,((W-lg.width)//2,250),lg)
    y=420
    for txt,fn,col in lines:
        tw=d.textlength(txt,font=fn); d.text(((W-tw)/2,y),txt,font=fn,fill=col); y+=int(fn.size*1.35)
    im.convert('RGB').save(f'g/{name}.png')
card('intro',[('How we plan acoustic treatment',f('b',74),WHITE),('A real room, measured and analysed —',f('m',36),(205,215,235)),('before a single panel is made.',f('m',36),(205,215,235)),('',f('m',20),WHITE),('PRATAMA BUILD & CONSTRUCTION · BALI',f('sb',24),GOLD)])
card('outro',[('Free room acoustic check',f('b',78),WHITE),('Send us your room size and a few photos.',f('m',36),(205,215,235)),('We send back the plan, the 3D view and the numbers.',f('m',36),(205,215,235)),('',f('m',24),WHITE),('WhatsApp  +62 857-4502-6574',f('b',44),GOLD),('pratamabuild.id',f('sb',30),WHITE)])
