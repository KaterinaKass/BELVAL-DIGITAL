"""Draws one unique SVG picture per service: its own colours, background pattern and drawing."""
import random,math
B,V,M,R,A,G,S,L,P='#2447ff','#7a3cff','#ec2f9b','#ff5548','#ffae3a','#12b892','#35b6ff','#cdbcff','#ffd2c2'
PAL=[(B,S,L),(M,A,P),(G,S,'#d9ffe9'),(V,M,P),(R,A,'#fff0c9'),(S,V,L),(A,M,'#fff0c9'),(B,M,A),(G,A,'#fff6cf'),(R,V,L),(S,G,'#e6fbff'),(M,B,S),(V,S,'#e6fbff'),(A,R,P),(B,G,'#d9ffe9')]
W='#fff';K='#14102e'
def R_(x,y,w,h,r=8,f=W,o=1,x2=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" opacity="{o}" {x2}/>'
def C(x,y,r,f=W,o=1): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" opacity="{o}"/>'
def D(d,f='none',s=W,w=6,o=1): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}"/>'
def T(x,y,t,z=40,f=W,a='middle'): return f'<text x="{x}" y="{y}" font-size="{z}" font-weight="700" text-anchor="{a}" fill="{f}">{t}</text>'
def g(c,*x): return f'<g class="{c}">'+''.join(x)+'</g>'
def win(x,y,w,h,*x2): return R_(x,y,w,h,12)+C(x+14,y+12,4,'#d6d3e6')+C(x+27,y+12,4,'#d6d3e6')+C(x+40,y+12,4,'#d6d3e6')+''.join(x2)
def phone(x,y,h,*i): w=h*.5;return R_(x,y,w,h,16,K)+R_(x+6,y+6,w-12,h-12,11)+''.join(i)
def person(x,y,s,f): return C(x,y,s,f)+f'<path d="M{x-s*1.9} {y+s*3.6}q0-{s*2.3} {s*1.9}-{s*2.3}t{s*1.9} {s*2.3}z" fill="{f}"/>'
def motif(k,a,b,c):
    m={
'landing':lambda:g('u',win(70,40,180,190,R_(92,74,136,16,8,a),R_(112,98,96,10,5,c),R_(122,120,76,24,12,b),R_(92,160,136,50,8,c))),
'card':lambda:g('u',R_(66,64,170,104,14,K,.9,'transform="rotate(-9 150 116)"'))+g('v',R_(86,74,170,104,14,W,1,'transform="rotate(5 170 126)"'),C(124,118,20,a),R_(156,108,74,12,6,b),R_(156,130,54,9,5,c)),
'cv':lambda:g('u',R_(88,28,120,164,10))+g('u',person(118,62,11,a),R_(146,54,48,10,5,b),R_(146,72,34,8,4,c),*[R_(104,118+i*17,[86,70,80][i],8,4,c) for i in range(3)])+g('v',R_(178,110,82,92,12,b),R_(188,120,62,38,6,W,.9),R_(188,168,40,9,5)),
'conf':lambda:g('u',D('M110 190h100M160 190v-40',s=K,w=9),R_(96,96,128,58,8,K))+g('v',R_(88,40,144,44,10),T(160,71,'9:00',28,a))+g('u',*[C(80+i*32,206,13,[W,c,b][i%3]) for i in range(6)]),
'services':lambda:''.join(g('uv'[i%2],R_(52+i*76,70+(-14 if i==1 else 8),66,100,14),C(85+i*76,102+(-14 if i==1 else 8),15,[a,b,a][i]),R_(66+i*76,130+(-14 if i==1 else 8),38,8,4,c),R_(66+i*76,146+(-14 if i==1 else 8),26,8,4,c)) for i in range(3)),
'shop':lambda:g('v','<path d="M84 98h152v96H84z" fill="#fff"/>',R_(104,124,44,70,4,a),R_(168,124,48,36,4,c))+g('u',*[f'<path d="M{76+i*28} 62h28v34a14 14 0 0 1-28 0z" fill="{[b,W][i%2]}"/>' for i in range(6)]),
'redesign':lambda:g('u',R_(58,62,120,110,10,W,.45),R_(74,80,88,12,6,W,.6),R_(74,104,60,10,5,W,.6))+g('v',win(142,46,126,122,R_(156,76,98,40,8,a),R_(156,124,44,30,8,b),R_(208,124,46,30,8,c))),
'lang':lambda:g('u',R_(54,50,110,70,20,K),T(109,99,'Moien',30))+g('v',R_(146,94,122,62,20),T(207,136,'Bonjour',27,a))+g('u',R_(84,148,96,50,18,b),T(132,182,'Hello',26)),
'booking':lambda:g('u',R_(82,50,156,146,14),R_(82,50,156,34,14,a),*[R_(98+(i%5)*26,98+(i//5)*28,18,18,5,[c,b][i==7]) for i in range(15)])+g('v',C(236,180,26,K),D('M224 180l9 9 15-18',w=5)),
'analytics':lambda:g('u',*[R_(70+i*36,180-h,24,h,7,W,.35+.1*i) for i,h in enumerate([40,64,52,90,112,136])])+g('v',D('M74 140l42-26 38 14 42-48 50-26',s=K,w=6),C(246,54,10,W)),
'hosting':lambda:g('v','<path d="M100 128a36 36 0 0 1 8-71 46 46 0 0 1 86-6 38 38 0 0 1 28 77z" fill="#fff"/>')+g('u',*[R_(104,146+i*28,112,22,7,K)+C(120,157+i*28,4,b)+C(134,157+i*28,4,a) for i in range(2)]),
'logo':lambda:g('u',C(132,112,62,W,.95),C(192,112,62,a,.85))+g('v',D('M160 59a62 62 0 0 1 0 106 62 62 0 0 1 0-106z',K,K,0,.9)),
'identity':lambda:''.join(g('uv'[i%2],R_(58+i*42,52+i*12,64,112,14,[W,a,K,b,c][i])) for i in range(5)),
'print':lambda:g('u',R_(64,54,92,130,6,W,1,'transform="rotate(-8 110 119)"'),R_(80,74,56,46,4,a,1,'transform="rotate(-8 110 119)"'))+g('v',R_(142,44,104,146,6,K,1,'transform="rotate(6 194 117)"'),T(194,112,'Aa',52,c),R_(164,132,60,10,5,b)),
'seo':lambda:g('u',R_(56,58,208,42,21),R_(78,75,86,8,4,c),*[R_(78,118+i*26,[150,124,138][i],14,7,W,[1,.6,.35][i]) for i in range(3)])+g('v',D('M234 79m-10 0a10 10 0 1 0 20 0a10 10 0 1 0-20 0M242 87l8 8',s=a,w=5)),
'local':lambda:g('u',D('M40 176l70-32 60 26 110-46M110 144v-84M170 170v-92',s=W,w=10,o=.5))+g('v',f'<path d="M164 170c-40-48-46-62-46-80a46 46 0 0 1 92 0c0 18-6 32-46 80z" fill="{K}"/>',C(164,90,19,b)),
'geo':lambda:g('u',R_(52,52,150,54,22),T(127,87,'Who can help?',19,K))+g('v',R_(104,122,164,62,22,K),D('M130 138l5 11 11 5-11 5-5 11-5-11-11-5 11-5z',b,b,1),R_(156,140,92,9,5,W),R_(156,158,64,9,5,c)),
'gads':lambda:g('u',R_(58,58,204,104,14),R_(76,76,34,18,6,a),R_(118,80,90,10,5,c),R_(76,108,150,14,7,b),R_(76,132,110,9,5,c))+g('v',f'<path d="M214 130l48 20-20 8-8 20z" fill="{K}" stroke="#fff" stroke-width="4"/>'),
'meta':lambda:g('u',phone(92,30,180,R_(104,46,66,70,8,a),C(120,140,9,b),R_(136,134,34,8,4,c),R_(104,160,60,8,4,c)))+g('v',R_(186,64,76,52,18,K),D('M224 101c-19-11-18-25-9-26 5 0 8 3 9 7 1-4 4-7 9-7 9 1 10 15-9 26z',b,b,1)),
'linkedin':lambda:g('u',D('M100 92l64 48 62-60M164 140v20',s=W,w=5,o=.7))+g('v',*[C(x,y,30,f)+person(x,y-6,8,t) for x,y,f,t in [(100,88,W,a),(226,76,K,c),(164,158,W,b)]]),
'tiktok':lambda:g('u',phone(112,22,192,R_(118,28,84,180,11,K)))+g('v',f'<path d="M144 92l42 26-42 26z" fill="{b}"/>',D('M232 160v-70l28-8v66',s=W,w=7),C(222,162,11),C(250,150,11)),
'email':lambda:g('u',R_(72,70,176,112,14),D('M78 80l82 60 82-60',s=a,w=7))+g('v',C(246,70,22,K),T(246,79,'3',24,b)),
'press':lambda:g('u',R_(72,44,176,152,8,W,1,'transform="rotate(-4 160 120)"'),T(150,86,'NEWS',34,K),R_(90,102,66,74,5,a,1,'transform="rotate(-4 120 140)"'))+g('v',*[R_(170,102+i*17,62,8,4,[c,b][i==0]) for i in range(5)]),
'film':lambda:g('u',R_(64,86,132,96,16,K),C(130,134,30,a),C(130,134,15,c))+g('v',f'<path d="M204 118l52-28v88l-52-28z" fill="#fff"/>',C(96,66,24),C(160,62,28,b)),
'evideo':lambda:g('u',*[D(f'M{60+i*66} 20L{30+i*62} 170h90z',W,W,0,.28) for i in range(4)])+g('v',*[person(56+i*42,158+(i%2)*10,13,[K,a][i==3]) for i in range(6)]),
'socialc':lambda:''.join(g('uv'[(i+i//3)%2],R_(80+(i%3)*56,38+(i//3)*56,50,50,10,[W,a,K,b,W,c,K,W,a][i])) for i in range(9)),
'reel':lambda:g('u',R_(66,56,66,122,14,W,.5))+g('u',R_(190,56,66,122,14,W,.5))+g('v',R_(118,32,84,164,16),R_(126,40,68,148,10,a),f'<path d="M148 92l32 21-32 21z" fill="#fff"/>'),
'motion':lambda:g('u',D('M54 160C100 30 150 210 190 100S260 60 270 60',s=W,w=5,o=.6))+g('v',C(90,104,26),R_(140,118,48,48,10,K),f'<path d="M226 62l30 52h-60z" fill="{b}"/>'),
'shoot':lambda:g('u',R_(74,74,172,116,20,K),R_(116,54,70,30,8,K),R_(196,88,34,14,6,b))+g('v',C(160,134,44),C(160,134,32,a),C(160,134,16,K),C(150,124,7)),
'studiop':lambda:g('u',f'<path d="M96 30h128v112q0 34 34 46H62q34-12 34-46z" fill="#fff" opacity=".9"/>')+g('v',person(160,92,18,a))+g('u',f'<path d="M40 52l48-18v52z" fill="{K}"/>',D('M54 62v126',s=K,w=5),f'<path d="M280 52l-48-18v52z" fill="{b}"/>',D('M266 62v126',s=K,w=5)),
'company':lambda:g('u',R_(62,60,90,136,8),*[R_(76+(i%3)*23,76+(i//3)*26,15,16,3,[c,b][i==4]) for i in range(12)])+g('v',R_(148,104,112,76,14,K),C(204,142,26,a),C(204,142,13,W),R_(164,92,34,14,5,K)),
'portrait':lambda:g('v',C(160,88,40,P),f'<path d="M78 220q0-82 82-82t82 82z" fill="{K}"/><path d="M118 92q-4-58 46-54 44 2 38 56-10-26-34-30-26 12-50 28z" fill="{a}"/>'),
'pevent':lambda:g('u',D('M30 50q65 40 130 0t130 0',s=W,w=4),*[C(x,y,9,f) for x,y,f in [(62,66,b),(110,66,W),(160,52,a),(212,70,W),(258,64,b)]])+g('v',D('M132 112h56l-28 40zM160 152v40M138 194h44',c,W,5),C(160,100,5,a)),
'sport':lambda:g('u',D('M30 190h260M50 206h220',s=W,w=5,o=.6))+g('v',C(196,56,17,K),D('M184 84l-34 34 34 20-8 46M150 118l-40-6M184 84l-30-6-24 20M184 90l26 18 26-8M162 128l-28 30-34 2',s=K,w=14)),
'aerial':lambda:g('u',*[R_(40+(i%4)*64,120+(i//4)*46,52,36,6,[W,c,a][i%3],.8) for i in range(8)])+g('v',R_(128,56,64,26,12,K),D('M128 62l-46-16M192 62l46-16M62 46h40M218 46h40',s=K,w=7),C(160,88,9,b)),
'arch':lambda:g('u',f'<path d="M60 210V96l60-30v144z" fill="#fff" opacity=".7"/>',f'<path d="M120 210V66l84 34v110z" fill="{K}"/>')+g('v',*[R_(134+(i%3)*22,104+(i//3)*26,13,15,2,[b,W][i%4==0]) for i in range(9)],f'<path d="M204 210v-80l56 18v62z" fill="{a}"/>'),
'street':lambda:g('u',f'<path d="M130 220l22-110h16l22 110z" fill="{K}" opacity=".7"/>',R_(40,70,62,140,4,W,.8),R_(218,44,70,166,4,W,.6))+g('v',D('M112 210V86q0-20 24-20',s=K,w=7),C(140,72,13,b),person(196,160,9,a)),
'movie':lambda:g('u',R_(80,98,160,94,10,K),R_(98,120,74,10,5,W),R_(98,142,110,10,5,c))+g('v','<g transform="rotate(-9 80 96)">',R_(80,64,160,30,6),*[f'<path d="M{90+i*38} 64h18l-14 30h-18z" fill="{a}"/>' for i in range(4)],'</g>'),
'theater':lambda:g('u','<path d="M40 20h240v30q-30 24-60 0-30 24-60 0-30 24-60 0-30 24-60 0z" fill="#fff"/>',f'<path d="M40 40q60 80 0 170zM280 40q-60 80 0 170z" fill="#fff" opacity=".7"/>')+g('v',f'<path d="M112 92h60v40q0 40-30 44-30-4-30-44z" fill="{K}"/>',D('M126 116h8M150 116h8M128 142q14 14 28 0',s=c,w=4),f'<path d="M158 104h54v38q0 38-27 42-27-4-27-42z" fill="{b}"/>',D('M170 128h8M192 128h8M172 162q13-14 26 0',s=K,w=4)),
'pads':lambda:g('u',R_(66,44,188,108,10),D('M110 152v52M210 152v52',s=K,w=8))+g('v',R_(140,60,40,76,12,a),R_(150,50,20,16,4,K),C(98,98,18,c),C(224,86,12,b)),
'p1':lambda:g('v',win(96,56,128,116,R_(112,86,96,40,8,a),R_(112,136,50,16,8,b))),
'p2':lambda:g('u',win(62,50,140,116,R_(78,80,108,40,8,a),R_(78,130,60,14,7,c)))+g('v',C(216,148,42,K),C(216,148,24,b),C(216,148,11)),
'p3':lambda:g('u',*[R_(66+i*40,178-h,28,h,8,[W,c,W,b,K][i]) for i,h in enumerate([44,70,60,104,132])])+g('v',D('M70 112l50-26 40 12 74-62M206 36h30v28',s=W,w=8)),
'p4':lambda:''.join(g('uv'[i%2],x) for i,x in enumerate([R_(54,48,96,66,12),R_(162,36,104,78,12,K),R_(54,126,70,70,35,b),R_(136,126,130,70,12,a),f'<path d="M196 56l34 20-34 20z" fill="{c}"/>',D('M154 180l26-24 22 14 40-32',s=W,w=6)]))}
    return m[k]()
def back(i,a,b,c,rng):
    t=i%9;o=''
    if t==0: o=''.join(C(rng.randint(0,320),rng.randint(0,240),rng.randint(50,120),[b,c,a][j%3],.75) for j in range(5))
    if t==1: o=''.join(f'<path d="M320 240L{320+500*math.cos(x)} {240+500*math.sin(x)} L{320+500*math.cos(x+.13)} {240+500*math.sin(x+.13)}z" fill="{[b,c][j%2]}" opacity=".55"/>' for j,x in enumerate([3.2+.26*k for k in range(7)]))
    if t==2: o=''.join(f'<circle cx="0" cy="240" r="{r}" fill="none" stroke="{[b,c][j%2]}" stroke-width="22" opacity=".6"/>' for j,r in enumerate(range(50,420,46)))
    if t==3: o=''.join(f'<path d="M0 {60+j*52}q40-40 80 0t80 0 80 0 80 0V240H0z" fill="{[b,c,a,b][j]}" opacity=".6"/>' for j in range(4))
    if t==4: o=''.join(f'<path d="M{x*80} {y*80}h80v80{["a80 80 0 0 1-80-80","z","a80 80 0 0 1-80 0z"][rng.randint(0,2)]}" fill="{rng.choice([b,c,a])}" opacity=".55"/>' for x in range(4) for y in range(3))
    if t==5: o=''.join(R_(x*40,0,40,240,0,[b,c][x%2],.15+.08*x) for x in range(8))
    if t==6: o=''.join(C(20+x*32,20+y*32,3+((x*y+i)%5)*1.6,[c,b][(x+y)%2],.75) for x in range(10) for y in range(7))
    if t==7: o=''.join(f'<path d="M{-100+x*70} 240L{60+x*70} 0h36L{-64+x*70} 240z" fill="{[b,c][x%2]}" opacity=".6"/>' for x in range(6))
    if t==8: o=f'<circle cx="320" cy="0" r="210" fill="{b}" opacity=".9"/><circle cx="320" cy="0" r="140" fill="{c}" opacity=".8"/><circle cx="0" cy="240" r="110" fill="{b}" opacity=".5"/>'
    return g('bk',o)
_n=[0]
def art(k,i):
    _n[0]+=1;n=_n[0];a,b,c=PAL[(i*4+i//15)%15]
    rng=random.Random(k);ang=[(0,0,1,1),(1,0,0,1),(0,1,1,0),(0,0,1,0)][i%4]
    return f'<svg class="art" viewBox="0 0 320 240" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><linearGradient id="q{n}" x1="{ang[0]}" y1="{ang[1]}" x2="{ang[2]}" y2="{ang[3]}"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs><rect width="320" height="240" fill="url(#q{n})"/>{back(i,a,b,c,rng)}{motif(k,a,b,c)}</svg>'
KEYS='landing card cv conf services shop redesign lang booking analytics hosting logo identity print seo local geo gads meta linkedin tiktok email press film evideo socialc reel motion shoot studiop company portrait pevent sport aerial arch street movie theater pads p1 p2 p3 p4'.split()
if __name__=='__main__':
    open('/private/tmp/claude-502/-Users-ekaterina--claude-spares-spare-b4XW16/80f15545-c527-440c-8f2f-34b6b6bbd4c4/scratchpad/sheet.html','w').write('<body style="margin:0;font-family:Arial;display:grid;grid-template-columns:repeat(9,1fr);gap:4px">'+''.join(art(k,i) for i,k in enumerate(KEYS)))
