import cairocffi as cairo, math
def hx(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
G=hx('1F5A4C'); G2=hx('2E7D67'); GD=hx('143D33'); AMB=hx('F2A93B'); AMB2=hx('E58A1F'); CORAL=hx('E2694A'); CORAL2=hx('C9503A')
INK=hx('15211D'); CREAM=hx('FAF6EE'); SAND=hx('EFE6D6'); SKY=hx('CDEBE2'); WHITE=(1,1,1)
W,H=1500,2250; s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); c.set_source_rgb(1,1,1); c.paint()
def col(x,a=1): c.set_source_rgba(*x,a)
def rr(x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def lin(x0,y0,x1,y1,a,b):
    g=cairo.LinearGradient(x0,y0,x1,y1); g.add_color_stop_rgb(0,*a); g.add_color_stop_rgb(1,*b); return g
def star(sx,sy,r1,r2):
    c.new_path()
    for k in range(10):
        r=r1 if k%2==0 else r2; a=-math.pi/2+k*math.pi/5; c.line_to(sx+r*math.cos(a),sy+r*math.sin(a))
    c.close_path()
def roundpoly(pts,r):
    n=len(pts); c.new_path()
    for i in range(n):
        p0=pts[i-1]; p1=pts[i]; p2=pts[(i+1)%n]
        v1=(p0[0]-p1[0],p0[1]-p1[1]); v2=(p2[0]-p1[0],p2[1]-p1[1])
        l1=math.hypot(*v1); l2=math.hypot(*v2)
        a=(p1[0]+v1[0]/l1*r,p1[1]+v1[1]/l1*r); b=(p1[0]+v2[0]/l2*r,p1[1]+v2[1]/l2*r)
        if i==0: c.move_to(*a)
        else: c.line_to(*a)
        c.curve_to(p1[0],p1[1],p1[0],p1[1],*b)
    c.close_path()
def phone_door(cx,top,w,h,bez=INK,scr=SKY,starc=AMB):
    col(bez); rr(cx-w/2,top,w,h,w*0.2); c.fill()
    m=w*0.12; c.set_source(lin(0,top,0,top+h,scr,hx('A9DCCF'))); rr(cx-w/2+m,top+m*1.4,w-2*m,h-m*2.6,w*0.11); c.fill()
    col(starc); star(cx,top+h*0.47,w*0.27,w*0.11); c.fill()

# A — Bali villa, layered roof, phone door (solid, gradient)
def mA(cx,cy,S,dark):
    wall=CREAM if dark else WHITE
    # shadow base
    col(GD if dark else SAND); rr(cx-S*0.40,cy+S*0.36,S*0.80,S*0.05,S*0.025); c.fill()
    # walls
    c.set_source(lin(0,cy,0,cy+S*0.38,wall,SAND)); c.rectangle(cx-S*0.30,cy-S*0.02,S*0.60,S*0.39); c.fill()
    # roof two tiers (Balinese)
    c.set_source(lin(cx-S*0.5,0,cx+S*0.5,0,CORAL,CORAL2)); roundpoly([(cx-S*0.46,cy+S*0.03),(cx-S*0.14,cy-S*0.22),(cx+S*0.14,cy-S*0.22),(cx+S*0.46,cy+S*0.03)],S*0.03); c.fill()
    c.set_source(lin(cx-S*0.3,0,cx+S*0.3,0,CORAL2,hx('A8402E'))); roundpoly([(cx-S*0.20,cy-S*0.20),(cx,cy-S*0.40),(cx+S*0.20,cy-S*0.20)],S*0.03); c.fill()
    # windows
    col(G if dark else G,0.9); rr(cx-S*0.24,cy+S*0.08,S*0.09,S*0.10,S*0.015); c.fill(); rr(cx+S*0.15,cy+S*0.08,S*0.09,S*0.10,S*0.015); c.fill()
    phone_door(cx,cy+S*0.06,S*0.19,S*0.31)
# B — phone silhouette, screen shows villa scene (negative space)
def mB(cx,cy,S,dark):
    w,h=S*0.50,S*0.80; x,y=cx-w/2,cy-h/2
    col(INK if not dark else CREAM); rr(x,y,w,h,w*0.18); c.fill()
    m=w*0.08
    c.set_source(lin(0,y,0,y+h,hx('FFE2B3'),hx('F6B98A'))); rr(x+m,y+m*1.6,w-2*m,h-m*3.2,w*0.11); c.fill()
    # sun
    col(AMB); c.arc(cx+w*0.16,y+h*0.30,w*0.10,0,2*math.pi); c.fill()
    # villa silhouette inside
    col(G); roundpoly([(cx-w*0.32,y+h*0.62),(cx,y+h*0.40),(cx+w*0.32,y+h*0.62)],w*0.03); c.fill()
    c.rectangle(cx-w*0.24,y+h*0.60,w*0.48,h*0.24); c.fill()
    col(AMB); rr(cx-w*0.06,y+h*0.68,w*0.12,h*0.16,w*0.03); c.fill()
    # sea line
    col(G2); c.rectangle(x+m,y+h*0.84,w-2*m,h*0.02); c.fill()
    # tap waves outside
    c.set_line_width(S*0.04); c.set_line_cap(cairo.LINE_CAP_ROUND); col(AMB)
    for r in (0.10,0.18):
        c.new_path(); c.arc(cx+w*0.5,y+h*0.12,S*r,-math.pi*0.45,math.pi*0.05); c.stroke()
# C — house outline badge: roof chevron over rounded phone, star review, waves from chimney
def mC(cx,cy,S,dark):
    body=CREAM if dark else G
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    col(AMB); roundpoly([(cx-S*0.42,cy-S*0.02),(cx,cy-S*0.40),(cx+S*0.42,cy-S*0.02),(cx+S*0.33,cy-S*0.02),(cx,cy-S*0.29),(cx-S*0.33,cy-S*0.02)],S*0.02); c.fill()
    col(body); rr(cx-S*0.25,cy-S*0.08,S*0.50,S*0.46,S*0.09); c.fill()
    inner=G if dark else CREAM
    col(inner); rr(cx-S*0.19,cy-S*0.02,S*0.38,S*0.34,S*0.06); c.fill()
    col(AMB); star(cx,cy+S*0.13,S*0.10,S*0.042); c.fill()
    col(body); c.arc(cx,cy+S*0.355,S*0.02,0,2*math.pi); c.fill()
# D — premium emblem (circle) with villa + phone door, serif wordmark
def mD(cx,cy,S,dark):
    ring=AMB
    col(G if not dark else GD); c.arc(cx,cy,S*0.46,0,2*math.pi); c.fill()
    c.set_line_width(S*0.025); col(ring); c.arc(cx,cy,S*0.40,0,2*math.pi); c.stroke()
    # villa
    col(CREAM); roundpoly([(cx-S*0.28,cy+S*0.02),(cx,cy-S*0.22),(cx+S*0.28,cy+S*0.02)],S*0.02); c.fill()
    c.rectangle(cx-S*0.20,cy+S*0.01,S*0.40,S*0.22); c.fill()
    col(G); c.rectangle(cx-S*0.20,cy+S*0.01,S*0.40,S*0.015); c.fill()
    phone_door(cx,cy+S*0.04,S*0.13,S*0.19,INK,SKY,AMB)
    col(AMB); c.rectangle(cx-S*0.30,cy+S*0.23,S*0.60,S*0.018); c.fill()
def word(x,y,size,cl,acc,serif=False,tag=True):
    face="Playfair Display" if serif else "Poppins"
    c.select_font_face(face,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    c.move_to(x,y); col(cl); c.show_text("Stay"); col(acc); c.show_text("Tap")
    if tag:
        c.select_font_face("Poppins",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size*0.23)
        col(hx('6B736F')); c.move_to(x+3,y+size*0.48); c.show_text("SCAN  ·  TAP  ·  STAY EASY")
items=[(mA,"A · Villa Bali atap bertingkat, pintu berupa HP",False),(mB,"B · HP berisi pemandangan villa saat senja",False),
       (mC,"C · Atap emas di atas layar dengan bintang ulasan",False),(mD,"D · Lencana bulat premium (gaya hotel/resor)",True)]
for i,(m,lbl,serif) in enumerate(items):
    y0=40+i*550
    c.select_font_face("Poppins",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(28); col(hx('4A524E')); c.move_to(60,y0+20); c.show_text(lbl)
    c.set_source(lin(0,y0+50,0,y0+390,G2,G)); rr(60,y0+50,340,340,80); c.fill()
    m(230,y0+220,300,True)
    col(hx('F4EFE5')); rr(440,y0+50,340,340,80); c.fill()
    m(610,y0+220,300,False)
    m(880,y0+215,150,False)
    word(970,y0+240,84,INK,G,serif)
s.write_to_png("pilihan_logo3.png")
