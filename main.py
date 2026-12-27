import os, zlib, struct, math
W=H=1024
px=bytearray(W*H*3)
def setp(x,y,c):
    if 0<=x<W and 0<=y<H:
        i=(y*W+x)*3; px[i:i+3]=bytes(c)
def blend(x,y,c,a):
    if 0<=x<W and 0<=y<H:
        i=(y*W+x)*3
        for k in range(3): px[i+k]=int(px[i+k]*(1-a)+c[k]*a)
def rect(x0,y0,x1,y1,c):
    for y in range(max(0,y0),min(H,y1)):
        for x in range(max(0,x0),min(W,x1)): setp(x,y,c)
def ellipse(cx,cy,rx,ry,c,a=1.0):
    for y in range(int(cy-ry),int(cy+ry)+1):
        for x in range(int(cx-rx),int(cx+rx)+1):
            if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1:
                if a>=1: setp(x,y,c)
                else: blend(x,y,c,a)
def circle(cx,cy,r,c,a=1.0): ellipse(cx,cy,r,r,c,a)
def poly(pts,c,a=1.0):
    ys=[p[1] for p in pts]
    for y in range(max(0,int(min(ys))),min(H,int(max(ys))+1)):
        nodes=[]
        for i in range(len(pts)):
            x1,y1=pts[i]; x2,y2=pts[(i+1)%len(pts)]
            if (y1<=y<y2) or (y2<=y<y1): nodes.append(x1+(y-y1)*(x2-x1)/(y2-y1))
        nodes.sort()
        for i in range(0,len(nodes)-1,2):
            for x in range(max(0,int(nodes[i])),min(W,int(nodes[i+1])+1)):
                if a>=1: setp(x,y,c)
                else: blend(x,y,c,a)
def line(x1,y1,x2,y2,w,c,a=1.0):
    n=max(abs(x2-x1),abs(y2-y1),1)
    for i in range(int(n)+1):
        t=i/n; circle(x1+(x2-x1)*t,y1+(y2-y1)*t,w/2,c,a)
def curve(pts,w,c,a=1.0):
    # quadratic-ish through points via Catmull-Rom sampling
    P=[pts[0]]+pts+[pts[-1]]
    for s in range(len(P)-3):
        p0,p1,p2,p3=P[s],P[s+1],P[s+2],P[s+3]
        for i in range(41):
            t=i/40
            x=0.5*((2*p1[0])+(-p0[0]+p2[0])*t+(2*p0[0]-5*p1[0]+4*p2[0]-p3[0])*t*t+(-p0[0]+3*p1[0]-3*p2[0]+p3[0])*t**3)
            y=0.5*((2*p1[1])+(-p0[1]+p2[1])*t+(2*p0[1]-5*p1[1]+4*p2[1]-p3[1])*t*t+(-p0[1]+3*p1[1]-3*p2[1]+p3[1])*t**3)
            circle(x,y,w/2,c,a)
def steam(cx,cy,s=1.0):
    for dx in (-34,0,34):
        curve([(cx+dx*s,cy),(cx+(dx-18)*s,cy-52*s),(cx+(dx+16)*s,cy-104*s),(cx+(dx-8)*s,cy-150*s)],13*s,(255,250,238),0.75)

# warm kitchen wall + tiles
for y in range(H):
    t=y/H; rect(0,y,W,y+1,(int(122+70*(1-t)),int(62+48*(1-t)),int(44+30*(1-t))))
for y in range(0,640,64): line(0,y,W,y,3,(90,48,36),0.35)
for x in range(0,W,128): line(x,0,x,640,3,(90,48,36),0.25)
# hanging lanterns (plain, no text)
for cx in (150,512,874):
    line(cx,0,cx,74,6,(60,34,26))
    ellipse(cx,128,72,58,(232,84,58)); ellipse(cx,128,52,58,(246,116,72)); ellipse(cx,128,28,58,(255,150,92))
    rect(cx-34,66,cx+34,82,(70,40,28)); rect(cx-34,176,cx+34,192,(70,40,28))
    circle(cx,128,120,(255,190,110),0.16)
# shelves with jars/bowls
for sy in (262,392):
    rect(36,sy,330,sy+18,(92,54,34)); rect(694,sy,988,sy+18,(92,54,34))
for i,c in enumerate([(214,84,64),(238,178,84),(96,150,120),(240,232,210)]):
    x=70+i*66; rect(x,196,x+44,262,c); rect(x+4,184,x+40,198,(80,48,32))
    x=724+i*66; ellipse(x+22,378,30,16,c); rect(x,378,x+44,392,c)
for i,c in enumerate([(96,150,120),(240,232,210),(214,84,64)]):
    x=84+i*82; ellipse(x+26,376,34,18,c); rect(x,376,x+52,392,c)
    x=742+i*82; rect(x,326,x+42,392,c); rect(x+4,314,x+38,328,(80,48,32))
# noren curtain strips behind chef (plain indigo, white circle motif)
for i in range(5):
    x=322+i*78; rect(x,206,x+68,348,(44,72,118)); circle(x+34,272,20,(245,240,226)); circle(x+34,272,11,(44,72,118))
rect(310,192,714,214,(70,42,28))

OCT=(238,116,104); OCTD=(204,82,80); OCTL=(255,158,140)
# back arms first (behind body): to shelf jar, to hanging ladle, seasoning, egg basket
curve([(430,560),(300,470),(190,420),(128,382)],44,OCTD)
curve([(600,560),(730,470),(850,420),(918,382)],44,OCTD)
curve([(420,620),(270,640),(168,700),(118,780)],46,OCTD)
curve([(610,620),(770,640),(880,700),(922,786)],46,OCTD)
# body / head
ellipse(512,520,178,196,OCT)
ellipse(512,486,158,168,(246,132,116))
ellipse(452,420,66,92,OCTL,0.55)
# spots
for cx,cy,r in [(402,520,16),(624,500,13),(596,606,18),(428,624,12)]:
    circle(cx,cy,r,OCTD,0.55)
# headband (hachimaki) with knot tails
poly([(344,392),(680,392),(668,452),(356,452)],(250,246,236))
poly([(344,392),(680,392),(676,420),(348,420)],(214,64,64))
circle(512,422,24,(214,64,64)); circle(512,422,13,(250,246,236))
poly([(668,404),(748,362),(762,402),(684,446)],(250,246,236))
poly([(676,438),(756,438),(742,486),(680,468)],(238,230,214))
# focused face: determined brows, eyes looking down at work, small grin
line(408,492,472,508,13,(70,36,36)); line(616,492,552,508,13,(70,36,36))
circle(442,532,27,(255,255,255)); circle(582,532,27,(255,255,255))
circle(450,542,13,(36,28,34)); circle(574,542,13,(36,28,34))
circle(455,537,4,(255,255,255)); circle(579,537,4,(255,255,255))
ellipse(392,584,34,20,(244,96,96),0.65); ellipse(632,584,34,20,(244,96,96),0.65)
curve([(478,596),(512,618),(548,594)],10,(110,44,44))
# chef coat collar
poly([(430,668),(512,742),(594,668),(640,760),(384,760)],(250,246,236))
poly([(430,668),(512,742),(470,760),(384,760)],(232,224,208))
line(512,742,512,760,8,(190,180,164))

# counter
rect(0,742,W,1024,(104,62,38))
rect(0,742,W,786,(150,96,58))
for x in range(40,W,150): line(x,800,x-30,1024,5,(82,48,30),0.6)
rect(0,786,W,800,(76,44,28))

# big stock pot left with ladle arm
ellipse(196,806,150,42,(52,56,66)); rect(46,806,346,952,(74,80,94)); ellipse(196,952,150,34,(52,56,66))
ellipse(196,802,132,34,(246,196,110)); ellipse(196,798,108,26,(255,220,150))
for cx,cy in [(140,796),(220,806),(268,792)]: ellipse(cx,cy,26,9,(120,190,110))
steam(196,780,0.9)
# ladle resting on the pot rim
line(128,796,84,742,13,(150,100,60)); ellipse(80,736,28,18,(190,196,206)); ellipse(80,733,18,10,(150,196,220))
# front-left arm stirring pot
curve([(420,680),(330,720),(258,764),(214,800)],48,OCT)
line(214,800,196,842,13,(120,78,48))
for cx,cy in [(150,700),(250,690),(330,730)]: circle(cx,cy,10,(255,240,210),0.8)

# ramen bowl center-right, noodle lift with chopsticks arm
def bowl(cx,cy,s=1.0):
    ellipse(cx,cy,128*s,38*s,(38,64,110))
    poly([(cx-128*s,cy),(cx+128*s,cy),(cx+82*s,cy+92*s),(cx-82*s,cy+92*s)],(52,88,146))
    ellipse(cx,cy+96*s,62*s,14*s,(38,64,110))
    ellipse(cx,cy-4*s,112*s,30*s,(250,204,118))
    for dx,dy in [(-58,-8),(0,-14),(58,-8),(-28,4),(34,4)]:
        ellipse(cx+dx*s,cy+dy*s,30*s,10*s,(255,226,150))
    # egg halves + narutomaki + greens
    ellipse(cx-66*s,cy-16*s,24*s,16*s,(255,250,238)); circle(cx-66*s,cy-16*s,10*s,(250,176,64))
    circle(cx+70*s,cy-16*s,18*s,(255,250,238)); circle(cx+70*s,cy-16*s,9*s,(244,130,160))
    for dx in (-16,8,28): ellipse(cx+dx*s,cy-18*s,16*s,8*s,(92,178,96))
    steam(cx,cy-34*s,0.75*s)
bowl(560,856,1.05)
bowl(852,884,0.82)
# noodles lifted from center bowl
for dx in (-36,-18,0,18,36):
    curve([(560+dx,838),(552+dx,760),(568+dx,700),(560+dx*0.4,652)],9,(255,226,150))
# chopsticks + arm holding them
curve([(606,664),(660,640),(700,624)],46,OCT)
line(700,624,574,646,9,(110,68,40)); line(706,646,584,660,9,(110,68,40))
circle(702,634,26,OCT)
# arm serving right bowl (under bowl edge) + arm sprinkling seasoning
curve([(620,700),(740,780),(812,842)],48,OCT)
curve([(596,640),(700,560),(790,540)],44,OCT)
# seasoning shaker gripped in that hand, tilted over the bowls
poly([(762,506),(812,494),(824,552),(774,564)],(214,84,64))
poly([(776,488),(808,480),(812,496),(780,504)],(90,54,36))
for cx,cy in [(758,592),(786,618),(816,596),(774,644),(806,652)]: circle(cx,cy,6,(120,190,110))
circle(796,548,25,OCT)
# remaining hands: jar (back-left), egg (back-right), greens (front-left), towel (front-right)
rect(96,322,152,392,(238,178,84)); rect(104,308,144,324,(80,48,32)); circle(124,384,27,OCT)
ellipse(922,376,34,44,(255,250,238)); circle(922,386,27,OCT)
# greens bunch held clear of the pot, front-left hand
for a in range(-55,56,22):
    r=math.radians(a-90); line(104,764,104+62*math.cos(r),764+62*math.sin(r),13,(92,178,96))
line(104,764,112,800,12,(70,150,80))
circle(114,796,27,OCT)
# striped towel draped over the front-right hand, clear of the bowl
poly([(900,742),(962,768),(946,862),(890,838)],(245,240,226))
poly([(900,742),(962,768),(956,798),(896,774)],(84,140,190))
poly([(894,806),(950,830),(946,862),(890,838)],(84,140,190))
circle(926,776,27,OCT)
# suckers on front arms
for cx,cy in [(330,722),(286,748),(664,642),(742,782),(700,560)]:
    circle(cx,cy,11,(255,205,190)); circle(cx,cy,5,(232,140,128))
# scattered scallions / chili on counter
for cx,cy,c in [(392,946,(92,178,96)),(430,970,(214,64,64)),(700,962,(92,178,96)),(742,940,(250,176,64))]:
    ellipse(cx,cy,22,9,c)

out=os.environ.get("ENTRY_OUTPUT_DIR","/output"); os.makedirs(out,exist_ok=True)
raw=b"".join(b"\x00"+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
def chunk(t,d): return struct.pack(">I",len(d))+t+d+struct.pack(">I",zlib.crc32(t+d)&0xffffffff)
png=b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",W,H,8,2,0,0,0))+chunk(b"IDAT",zlib.compress(raw,9))+chunk(b"IEND",b"")
path=os.path.join(out,"entry.png"); open(path,"wb").write(png)
print(path, W, H, len(png))
