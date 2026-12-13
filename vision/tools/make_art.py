from pathlib import Path
import random, math, html, io
import cairosvg
from PIL import Image, ImageChops
W,H=960,540
OUT=Path(__file__).resolve().parents[1]/'assets'
class Art:
 def __init__(self,seed): self.r=random.Random(seed); self.a=[]; self.defs=[]; self.n=0; self.city_parts=None
 def add(self,s): self.a.append(s)
 def grad(self,colors, x1=0,y1=0,x2=0,y2=1):
  self.n+=1; k='g'+str(self.n); self.defs.append(f'<linearGradient id="{k}" x1="{x1*100}%" y1="{y1*100}%" x2="{x2*100}%" y2="{y2*100}%">'+''.join(f'<stop offset="{i/(len(colors)-1)*100}%" stop-color="{c}"/>' for i,c in enumerate(colors))+'</linearGradient>');return f'url(#{k})'
 def glow(self,x,y,rx,ry,c,op=.5):
  self.n+=1;k='g'+str(self.n);self.defs.append(f'<radialGradient id="{k}"><stop stop-color="{c}" stop-opacity="{op}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>');self.ell(x,y,rx,ry,f'url(#{k})')
 def rect(self,x,y,w,h,f,stroke='none',sw=1,op=1,rx=0): self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"/>')
 def ell(self,x,y,rx,ry,f,op=1,stroke='none'): self.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" opacity="{op}" stroke="{stroke}"/>')
 def poly(self,p,f,stroke='none',sw=1,op=1): self.add(f'<polygon points="'+ ' '.join(f'{x},{y}' for x,y in p)+f'" fill="{f}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"/>')
 def line(self,x,y,x2,y2,c,sw=1,op=1): self.add(f'<path d="M{x} {y}L{x2} {y2}" stroke="{c}" stroke-width="{sw}" opacity="{op}" stroke-linecap="round"/>')
 def path(self,d,f,stroke='none',sw=1,op=1): self.add(f'<path d="{d}" fill="{f}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"/>')
 def text(self,x,y,s,size,c,weight='normal',anchor='start'):self.add(f'<text x="{x}" y="{y}" fill="{c}" font-family="DejaVu Sans,sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{html.escape(s)}</text>')
 def group(self,clip): self.n+=1;k='g'+str(self.n);self.defs.append(f'<clipPath id="{k}">{clip}</clipPath>');self.add(f'<g clip-path="url(#{k})">')
 def end(self):self.add('</g>')
 def save(self,name):
  svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>'+''.join(self.defs)+'</defs>'+''.join(self.a)+'</svg>'
  (OUT/(name+'.svg')).write_text(svg)
  png=cairosvg.svg2png(bytestring=svg.encode());im=Image.open(io.BytesIO(png)).convert('RGB');im.save(OUT/(name+'.jpg'),quality=89,optimize=True);self.depth(name)
 def depth(self,name):
  # Export three compositable layers. The fixed foreground keeps hotspots aligned.
  start,parts,stop=self.city_parts
  grouped=start>0 and self.a[start-1].startswith('<g clip-path=')
  prefix=self.a[:start-1] if grouped else self.a[:start]
  suffix=self.a[stop+1:] if grouped else self.a[stop:]
  def render(items):
   svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>'+''.join(self.defs)+'</defs>'+''.join(items)+'</svg>'
   return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert('RGBA')
  base=render(prefix)
  if grouped:
   clip=self.a[start-1]
   mask=render([clip,'<rect width="960" height="540" fill="white"/>','</g>']).getchannel('A')
   base.putalpha(ImageChops.subtract(base.getchannel('A'),mask))
  fg=Image.alpha_composite(base,render(suffix))
  bg=render(self.a[start:parts[2]])
  near=render(self.a[parts[2]:stop])
  bg.convert('RGB').save(OUT/(name+'-far.jpg'),quality=89,optimize=True)
  near.save(OUT/(name+'-near.png'),optimize=True)
  fg.save(OUT/(name+'-front.png'),optimize=True)
 def city(self,y=370,sky=True):
  start=len(self.a);parts=[]
  if sky:self.rect(0,0,960,540,self.grad(['#101a35','#394160','#715674']));self.glow(660,150,400,160,'#a2688b',.24)
  for layer in range(3):
   parts.append(len(self.a))
   x=-25; floor=y+layer*18
   while x<960:
    w=self.r.randint(27,92);h=self.r.randint(55,230)*(0.78+layer*.18);top=int(floor-h); col=['#303b54','#222c43','#172337'][layer];self.rect(x,top,w-4,h,self.grad([col,['#263147','#192437','#101b2b'][layer]],0,0,1,0));self.rect(x+3,top-3,w-10,4,'#41465c',op=.65);self.rect(x+w-10,top+2,5,h-2,'#111a2a',op=.37);self.line(x+2,top+4,x+2,floor,'#8790a4',.7,.13)
    for seam in range(top+35,int(floor),48):self.line(x+3,seam,x+w-10,seam,'#77849a',.6,.12)
    if self.r.random()<.25:self.line(x+w*.55,top,x+w*.55,top-22,'#47536b',2);self.ell(x+w*.55,top-22,2,2,'#e99aab',.8)
    for yy in range(top+11,int(floor)-5,13+layer*3):
     for xx in range(x+6,x+w-8,11+layer*2):
      if self.r.random()<.49:self.rect(xx,yy,4+layer,6,self.r.choice(['#dbb18e','#997da5','#82b0bd','#626e96']),op=self.r.uniform(.25,.8))
    x+=w
  self.city_parts=(start,parts,len(self.a))
 def floor(self,y,colors=['#272a3c','#101726']):
  self.rect(0,y,960,540-y,self.grad(colors))
  for i in range(-6,12):self.line(480+(i-3)*25,y,480+(i-3)*170,540,'#a798ab',1,.14)
  for yy in [y+15,y+38,y+70,y+115,y+170]:self.line(0,yy,960,yy,'#a798ab',1,.12)
 def plant(self,x,y,s=1):
  self.poly([(x-17*s,y-35*s),(x+18*s,y-35*s),(x+13*s,y),(x-12*s,y)],'#64535e','#25202f',2);self.ell(x,y-35*s,18*s,5*s,'#2c2930')
  for dx,dy in [(-30,-80),(24,-95),(-12,-116),(37,-62),(3,-76)]:
   self.line(x,y-34*s,x+dx*s,y+dy*s,'#54766d',2*s);self.ell(x+dx*s,y+dy*s,11*s,22*s,'#3f655f',.95)
 def mag(self,x,y,w=58,h=76,angle=0,issue='01'):
  self.add(f'<g transform="translate({x} {y}) rotate({angle})">');self.rect(3,4,w,h,'#151324',rx=2);self.rect(0,0,w,h,self.grad(['#b04d67','#382a51']), '#e7a8b0',.8,rx=1);self.text(w/2,h*.18,'ICE SPICE',w*.145,'#ffe8cd','bold','middle');self.ell(w*.52,h*.50,w*.24,h*.23,'#dc815b');self.path(f'M{w*.26} {h*.78} Q{w*.5} {h*.48} {w*.74} {h*.78}Z','#302441');self.ell(w*.52,h*.49,w*.12,h*.13,'#d6a080');self.text(w*.08,h*.90,'AFTER HOURS',w*.08,'#fff1d5','bold');self.text(w*.8,h*.90,issue,w*.08,'#fff1d5');self.end()
 def finish(self):
  # quiet edge vignette and restrained grain dashes
  for x,y in [(0,0),(960,0),(0,540),(960,540)]:self.glow(x,y,230,170,'#080b14',.45)
  for i in range(750):
   x=self.r.randrange(960);y=self.r.randrange(540);self.rect(x,y,self.r.choice([1,2]),1,'#e8cad5' if i%2 else '#030713',op=.045)

def room():
 a=Art(11);a.rect(0,0,960,540,a.grad(['#25233a','#393144','#151823']));a.group('<rect x="185" y="35" width="620" height="315"/>');a.city(303);a.end();a.rect(174,24,642,337,'none','#111725',16);a.rect(190,40,610,305,'none','#5c5268',3);a.rect(491,35,11,315,'#24283a');a.rect(185,203,620,8,'#27283a');a.rect(162,350,666,16,'#4d414e');a.poly([(0,0),(169,0),(150,340),(0,387)],'#252337');a.poly([(960,0),(817,0),(840,348),(960,386)],'#232438');
 for x in range(14,165,18):a.line(x,0,x-9,350,'#71617a',2,.20)
 for x in range(835,960,18):a.line(x,0,x+8,350,'#71617a',2,.18)
 a.rect(0,409,960,131,a.grad(['#503b43','#211d2c']));a.poly([(0,397),(960,397),(905,430),(42,430)],'#6d5051');a.line(0,399,960,399,'#b17b72',2,.5);
 for row in range(12):
  yy=401+row*2.2;a.path(f'M{row*3} {yy} Q{260+row*7} {yy-2} {510+row*4} {yy+1} T{960-row*4} {yy}', 'none', '#d2a28c' if row%3==0 else '#3d303b', .65, .24)
 a.rect(52,431,16,109,'#231f2b');a.rect(864,431,19,109,'#231f2b');a.glow(157,346,210,145,'#edb07b',.45);a.ell(128,398,48,7,'#302936');a.line(126,394,126,299,'#b18b75',6);a.poly([(79,309),(99,262),(151,262),(177,309)],a.grad(['#9b756c','#e8be8a']),'#463744',2);a.ell(128,310,48,6,'#ffe0aa',.8);a.rect(335,289,207,112,'#151b29','#786375',3,rx=5);a.rect(345,299,187,89,a.grad(['#1a3049','#374963']));a.text(357,320,'LEX / NIGHT DESK',10,'#9db9c3','bold');
 for i in range(5):a.rect(358,331+i*9,48+(i*17)%88,2,'#a7a7c3',op=.55)
 a.rect(424,401,28,12,'#292534');a.ell(438,414,46,5,'#242331');a.poly([(320,426),(520,426),(554,446),(294,446)],'#292c3d','#877180');
 for i in range(13):a.line(319+i*16,429,312+i*18,441,'#8b8192',1,.4)
 for yy in [432,436,440]:a.line(310-(yy-429)*.8,yy,533+(yy-429)*.8,yy,'#a49a9d',.7,.5)
 a.ell(622,401,25,7,'#25212c');a.rect(609,366,28,34,'#bd9b93',rx=4);a.ell(623,366,14,5,'#4e353b');a.ell(641,380,8,9,'none',1,'#bd9b93');a.mag(690,376,65,80,-13,'01');a.mag(748,390,59,72,9,'02');a.plant(850,400,1.05);a.rect(0,475,960,65,'#161925',op=.55);a.finish();a.save('window-seat')

def street():
 a=Art(22);a.city(341);a.floor(345);a.poly([(0,0),(274,76),(340,343),(0,445)],'#202536','#5e526d');a.poly([(960,0),(704,72),(627,346),(960,437)],'#27263b','#59536e');a.poly([(0,320),(290,290),(340,343),(0,445)],'#4e3e51');a.poly([(960,314),(676,285),(627,346),(960,437)],'#423b50');
 for i in range(5):
  x=18+i*48;y=52+i*17;a.rect(x,y,32,45,'#101d30','#5b5267');a.rect(x+4,y+4,24,37,'#697c98',op=.38)
  x=735+i*46;y=74-i*13;a.rect(x,y,33,49,'#18253b','#675c75');a.rect(x+4,y+4,25,41,'#b08b99',op=.4)
 a.poly([(0,205),(225,232),(254,348),(0,393)],'#101e30','#9d647f',2);a.glow(122,277,160,115,'#de659e',.28);a.rect(32,224,158,42,'#38243d','#de82a9',2);a.text(111,252,'RAINLINE',19,'#ffd2de','bold','middle');a.poly([(36,281),(178,292),(195,346),(36,369)],'#544663','#886b86');
 for x in [78,123,166]:a.line(x,289,x+5,353,'#b58d9b',2,.7)
 a.poly([(728,205),(960,170),(960,377),(695,339)],'#162536','#57778b',2);a.rect(773,225,165,34,'#26414b','#91c2c0',2);a.text(855,248,'24H / MARKET',15,'#b8e4db','bold','middle');a.poly([(759,273),(936,260),(936,354),(731,327)],'#a8aa92',op=.62);a.line(825,270,820,338,'#303b4b',4);a.line(892,264,891,347,'#303b4b',4);a.rect(672,266,48,89,'#304453','#8fbac1',2,rx=3);a.rect(678,274,36,52,'#9ac4bc');
 for i in range(4):a.rect(681,279+i*11,29,6,['#d09a9f','#6a8ea1','#d3c191','#738a7e'][i]);a.rect(682,332,25,5,'#111d2a');
 a.line(302,346,302,173,'#131b2b',6);a.line(302,176,328,176,'#131b2b',5);a.glow(328,177,95,85,'#efbd91',.34);a.ell(328,177,12,4,'#f8d7a5');a.line(638,345,638,203,'#121e30',5);a.ell(638,202,7,10,'#e7a390');
 for i in range(135):
  x=a.r.randrange(960);y=a.r.randrange(352,535);a.line(x,y,x+a.r.randrange(3,46),y,a.r.choice(['#95718f','#6c9fae','#caa28f']),a.r.uniform(.5,2),a.r.uniform(.06,.25))
 for x in [130,810]:a.glow(x,425,110,70,'#dd789e' if x==130 else '#7dcbc0',.24)
 a.finish();a.save('rainline')

def store():
 a=Art(33);a.rect(0,0,960,540,a.grad(['#514956','#7e6663','#252d3c']));a.poly([(0,0),(960,0),(760,110),(200,110)],'#b0a092');
 for x in [130,390,650]:a.poly([(x,12),(x+170,12),(x+135,30),(x+15,30)],'#f7e1b9');a.glow(x+75,29,125,65,'#f8d7a6',.35)
 a.group('<rect x="45" y="90" width="425" height="282"/>');a.city(325);a.end();a.rect(45,90,425,282,'none','#342c3b',9);a.line(254,90,254,370,'#4d4352',6);a.line(45,240,470,240,'#4d4352',6);a.floor(370,['#7b6e6d','#32313d']);a.rect(495,93,415,286,'#34434b','#7f9a9d',3,rx=4)
 for x in [503,637,771]:
  a.rect(x,104,127,259,a.grad(['#758e94','#2e4855']),'#1f3542',3);a.rect(x+5,109,117,7,'#cfdfcd')
  for j in range(5):
   a.rect(x+5,151+j*40,117,3,'#d4baa1');
   for k in range(7):
    c=a.r.choice(['#bc827c','#a9b08e','#c0a17e','#5e8593','#d9c7a1']);a.rect(x+10+k*15,126+j*40,10,23,c,rx=2);a.rect(x+11+k*15,133+j*40,8,6,'#eee0c1',op=.5)
  a.line(x+112,205,x+112,238,'#e2d7c1',3);a.poly([(x+6,120),(x+15,120),(x+100,358),(x+82,358)],'#e0f1f0',op=.08)
 a.poly([(0,345),(239,340),(303,398),(0,464)],'#91736f','#453642',2);a.poly([(0,464),(303,398),(303,540),(0,540)],'#524252');a.rect(55,315,87,48,'#242b39','#a18c88',2,rx=3);a.rect(61,321,75,35,'#6e9790');a.text(71,341,'OPEN',12,'#d7e9d5','bold');a.rect(315,265,149,172,'#443747','#a78b82',2);a.text(390,284,'MUSIC / PRESS',11,'#f3cda6','bold','middle')
 for j in range(2):
  for i in range(3):a.mag(324+i*44,294+j*66,40,57,0,str(j*3+i+1).zfill(2))
 a.glow(390,370,120,110,'#f3bf9b',.2);a.finish();a.save('corner-store')

def train():
 a=Art(44);a.rect(0,0,960,540,a.grad(['#3d344b','#6f6379','#343949']));a.poly([(0,0),(960,0),(835,106),(125,106)],'#807687');a.rect(170,24,620,12,'#e4cfbd',rx=5);a.glow(480,42,420,65,'#f3d9ba',.22);a.group('<rect x="72" y="111" width="816" height="214" rx="18"/>');a.city(290);a.end();a.rect(64,103,832,230,'none','#292c40',14,rx=24)
 for x in [269,480,691]:a.rect(x,108,13,218,'#34354a');a.line(x+3,111,x+3,322,'#a08e9e',2,.5)
 a.floor(375,['#6b6576','#272c3d']);
 for x in [0,655]:
  a.rect(x,331,305,94,a.grad(['#66728b','#353c58']),'#242b40',3,rx=13);a.poly([(x,413),(x+305,413),(x+285,463),(x+18,463)],'#4c5976','#2a3044',3)
  for xx in range(x+62,x+305,62):a.line(xx,338,xx,418,'#292f44',2,.8)
  a.rect(x+8,462,280,12,'#2c3043')
 for x in [310,650]:a.line(x,58,x,472,'#b1a2ad',6);a.line(x+2,58,x+2,472,'#e0c9c2',1.5);a.rect(x-12,65,24,8,'#5c5669',rx=4)
 for i in range(7):x=140+i*112;a.line(x,68,x,87,'#c4aeb1',3);a.path(f'M{x-11} 87 L{x+11} 87 L{x} 106 Z','none','#d1b8bc',3)
 a.rect(359,50,242,33,'#192536','#ad9ba8',2,rx=4);a.text(480,71,'NEXT / AFTERLIGHT',14,'#e6b9a3','bold','middle');a.mag(718,416,51,65,-8,'04');a.finish();a.save('last-train')

def rooftop():
 a=Art(55);a.city(375);a.glow(770,65,160,85,'#c1a1d5',.16);a.floor(377,['#4a465c','#222638']);a.rect(0,336,960,28,'#4b4b60');a.rect(0,364,960,37,'#30364b');a.line(0,337,960,337,'#77718b',2,.65)
 for x in range(20,960,75):a.line(x,306,x,365,'#222a3d',5);a.line(x+1,306,x+1,365,'#777387',1)
 a.line(0,305,960,305,'#31394e',5);a.line(0,324,960,324,'#31394e',3);a.rect(58,177,140,124,a.grad(['#60516b','#292e43']),'#242b3e',2,rx=8);a.ell(128,177,70,18,'#766581');a.poly([(58,180),(128,140),(198,180)],'#52485e');a.ell(128,301,69,15,'#34384c')
 for x in [70,185]:a.line(x,299,x-16 if x==70 else x+16,402,'#252b3d',8)
 a.line(64,352,193,352,'#2a3043',5);a.line(861,150,861,373,'#262d40',5)
 for y in [158,180,203]:a.line(821,y,901,y,'#4e536a',3)
 a.ell(861,149,3,3,'#f193a6');a.rect(660,389,145,45,'#33394c','#73718a',2);a.rect(674,396,117,9,'#171f31');
 for i in range(10):a.line(680+i*11,399,680+i*11,405,'#7a7890',1)
 a.rect(355,428,220,15,'#75616d','#303244',2);a.rect(365,443,10,52,'#343648');a.rect(555,443,10,52,'#343648');a.mag(462,407,54,65,8,'05');a.plant(890,466,.8);a.finish();a.save('rooftop')

def cafe():
 a=Art(66);a.rect(0,0,960,540,a.grad(['#392d40','#79605b','#2b293b']));a.group('<rect x="28" y="87" width="590" height="275" rx="6"/>');a.city(309);a.end();a.rect(28,87,590,275,'none','#44333f',10,rx=6);a.line(224,90,224,358,'#4e3947',8);a.line(420,90,420,358,'#4e3947',8);a.line(28,249,618,249,'#4e3947',6);a.floor(368,['#715752','#332938']);a.rect(645,66,280,288,'#342b3a','#937b78',3);a.text(785,91,'AFTERLIGHT',19,'#eac398','bold','middle');a.text(785,110,'COFFEE / LATE HOURS',9,'#d3b2a2','normal','middle')
 for j in range(3):
  a.rect(660,157+j*61,250,5,'#97746d')
  for i in range(10):a.rect(665+i*24,132+j*61,16,24,a.r.choice(['#a38383','#8b8b91','#b4a184','#626e81']),rx=2)
 a.poly([(632,319),(960,319),(960,363),(611,363)],'#a47e70','#4d3b45',2);a.rect(632,363,328,177,'#4c3944');
 for x in range(647,960,28):a.line(x,368,x,540,'#795a61',1,.5)
 for x in [140,335,550]:
  a.line(x,0,x,83,'#292637',3);a.poly([(x-26,98),(x-15,75),(x+15,75),(x+26,98)],'#b88d75','#43313d',2);a.ell(x,98,26,5,'#fbd5a5');a.glow(x,124,100,113,'#f9c489',.25)
 for x,y in [(145,408),(435,446)]:
  a.ell(x,y,109,28,'#493541');a.ell(x,y-7,108,25,a.grad(['#ad8171','#6d4b50']));a.line(x,y+16,x,y+85,'#3b2d3b',12);a.ell(x,y+85,40,6,'#312735');a.ell(x-35,y-7,17,6,'#d6b8a7');a.rect(x-46,y-28,22,20,'#d6b8a7',rx=4);a.ell(x-35,y-28,11,4,'#58404a');a.mag(x+20,y-25,45,57,12,'06')
 a.plant(32,387,.8);a.rect(708,280,70,39,'#2b2936','#a88a80',2,rx=4);a.ell(743,298,17,13,'#171b29');a.ell(743,298,5,4,'#c77f90');a.finish();a.save('afterlight-cafe')
for f in [room,street,store,train,rooftop,cafe]:f()
