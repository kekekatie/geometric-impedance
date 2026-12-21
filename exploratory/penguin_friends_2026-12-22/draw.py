import json,cairocffi as C
E=json.load(open('ex.json'));W,H=1500,2040
s=C.ImageSurface(C.FORMAT_ARGB32,W,H);c=C.Context(s)
hx=lambda h:tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
BG,INK,MUT='faf8f4','22262e','6b7078'
SH=['e6e4de','d2d0c9'];CH=['9fd3cf','5fb0ad'];HOT='e8623f'
def fill(h):c.set_source_rgb(*hx(h))
c.rectangle(0,0,W,H);fill(BG);c.fill()
def text(t,x,y,sz,col=INK,b=False,al='l'):
    c.select_font_face('Inter',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if b else C.FONT_WEIGHT_NORMAL);c.set_font_size(sz)
    w=c.text_extents(t)[4];c.move_to(x-(w if al=='r' else w/2 if al=='c' else 0),y);fill(col);c.show_text(t)
def strip(e,w,x0,y0,wd,ht,sc):
    T=e[w]['tris'];P=e[w]['path'];hot={P[i] for i in e['m']}
    c.save();c.rectangle(x0,y0,wd,ht);c.clip();ox=x0+wd/2-e['L']*sc/2;oy=y0+ht/2
    def tri(t):
        c.move_to(ox+t[2]*sc,oy-t[3]*sc);c.line_to(ox+t[4]*sc,oy-t[5]*sc);c.line_to(ox+t[6]*sc,oy-t[7]*sc);c.close_path()
    onp=set(P)
    for i,t in enumerate(T):
        tri(t);fill(HOT if i in hot else (SH if t[1] else CH)[t[0]]);c.fill_preserve();fill(BG);c.set_line_width(2);c.stroke()
    for i in P: tri(T[i]);fill(INK);c.set_line_width(2.6);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
    c.set_line_width(5);fill(INK);c.move_to(ox,oy);c.line_to(ox+e['L']*sc,oy);c.stroke()
    for X in(ox,ox+e['L']*sc):c.arc(X,oy,10,0,7);c.fill()
    c.restore()
def code(e,y,x0,wd):
    n=len(e['A']['path']);q=min(62,wd/n);x=x0+(wd-n*q)/2
    for r,w in enumerate('AB'):
        text(w,x-22,y+r*(q+6)+q*.68,26,MUT,True,'r')
        for i,p in enumerate(e[w]['path']):
            t=e[w]['tris'][p];c.rectangle(x+i*q+2,y+r*(q+6),q-4,q);fill(HOT if i in e['m'] else (SH if t[1] else CH)[t[0]]);c.fill()
            text(str(t[0]),x+i*q+q/2,y+r*(q+6)+q*.67,28,'ffffff' if i in e['m'] else INK,True,'c')
    return x,q,y+2*(q+6)
def bracket(x,q,y,i,j,t,col):
    a,b=x+i*q+4,x+(j+1)*q-4;fill(col);c.set_line_width(4);c.move_to(a,y);c.line_to(a,y+12);c.line_to(b,y+12);c.line_to(b,y);c.stroke();text(t,(a+b)/2,y+44,25,col,True,'c')
M=60
text('A lone 7, and an 8 with friends',M,84,50,b=True)
text('The same straight walk through two worlds that agree at both ends',M,130,28,MUT)
lx=M
for col,t in((SH[1],'same tile in both worlds'),(CH[1],'rearranged tile'),(HOT,'the walker reads a different type')):
    c.rectangle(lx,162,30,30);fill(col);c.fill();text(t,lx+42,186,25);lx+=c.text_extents(t)[4]+42+44
def panel(e,y,title,br,st):
    text(title,M,y,36,b=True);hw=(W-2*M-30)/2;sc=min(105,(hw-50)/e['L'])
    for k,w in enumerate('AB'):
        strip(e,w,M+k*(hw+30),y+26,hw,460,sc);text('World '+w,M+k*(hw+30)+2,y+524,26,MUT,True)
    x,q,yy=code(e,y+590,M,W-2*M)
    i,j,n=st;a,b=x+(i+.5)*q,x+(j+.5)*q;Y=y+574;fill(HOT);c.set_line_width(4);c.move_to(a,Y+10);c.line_to(a,Y);c.line_to(b,Y);c.line_to(b,Y+10);c.stroke();text(n,(a+b)/2,Y-12,26,HOT,True,'c')
    for i,j,t,col in br:bracket(x,q,yy+4,i,j,t,col)
seven,eight=E
panel(seven,270,'A lone 7: one long rearrangement',[(2,9,'rearranged all the way across','2f7f7c')],(2,9,'7 steps'))
panel(eight,1130,'An 8 with friends: two small, separate rearrangements',[(2,4,'one swap','2f7f7c'),(5,11,'nothing changed in here',MUT),(12,14,'another swap','2f7f7c')],(4,12,'8 steps'))
text('Real tilings, one example of each. 0 = thick half-tile, 1 = thin half-tile.',M,H-52,24,MUT)
s.write_to_png('lone_7_and_8_with_friends.png')
