import cairocffi as cairo, math, importlib.util, sys
src=open('logo3.py').read().split("items=[")[0]
src=src.replace("W,H=1500,2250; s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); c.set_source_rgb(1,1,1); c.paint()","c=None")
ns={}; exec(src,ns)
def make(w,h,fn,fmt=cairo.FORMAT_ARGB32):
    s=cairo.ImageSurface(fmt,w,h); ctx=cairo.Context(s); ns['c']=ctx; fn(ctx,w,h); return s
G=ns['G'];G2=ns['G2']
def icon(pad,bgfull):
    def f(ctx,w,h):
        if bgfull:
            ctx.set_source(ns['lin'](0,0,0,h,G2,G)); ctx.paint()
        ns['mD'](w/2,h/2,w*(1-2*pad),True)
    return f
for sz in (192,512):
    make(sz,sz,icon(0.06,True),cairo.FORMAT_RGB24).write_to_png(f'icon-{sz}.png')
make(512,512,icon(0.17,True),cairo.FORMAT_RGB24).write_to_png('icon-maskable-512.png')
make(64,64,icon(0.0,False)).write_to_png('favicon.png')
make(400,400,icon(0.0,False)).write_to_png('emblem.png')
def horiz(dark):
    def f(ctx,w,h):
        ns['mD'](h/2,h/2,h*0.98,dark)
        ns['word'](h*1.08,h*0.60,h*0.52,ns['CREAM'] if dark else ns['INK'],ns['AMB'] if dark else ns['G'],False,True)
    return f
make(1100,200,horiz(False)).write_to_png('logo-horizontal.png')
make(1100,200,horiz(True)).write_to_png('logo-horizontal-gelap.png')
