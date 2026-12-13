from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import random, math
P=Path(__file__).resolve().parents[1]/'assets'; P.mkdir(exist_ok=True); r=random.Random(1420)
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def font(n):return ImageFont.truetype(F,n)
def texture(name,base,kind):
 im=Image.new('RGB',(128,128)); px=im.load()
 for y in range(128):
  for x in range(128):
   n=r.randint(-5,5); v=0
   if kind=='wood':v= int(5*math.sin(x*.34+math.sin(y*.09)*.8))-(18 if x%32<2 else 0)+(5 if x%32==2 else 0)
   if kind=='brick':v= -20 if y%16<2 or (x+((y//16)%2)*16)%32<2 else int(4*math.sin(x*.13))
   if kind=='tile':v=-24 if x%32<2 or y%32<2 else 3
   if kind=='road':v=r.randint(-8,8)+(4 if (x+y)%9==0 else 0)
   if kind=='plaster':v= int(3*math.sin(y*.09))
   px[x,y]=tuple(max(0,min(255,b+n+v)) for b in base)
 d=ImageDraw.Draw(im)
 if name=='plaster':d.rectangle((0,115,127,127),fill='#343044');d.line((0,115,127,115),fill='#70616b',width=2)
 im.save(P/(name+'.png'))
for p in [('plaster',(103,91,107),'plaster'),('wood',(116,83,70),'wood'),('brick',(73,70,92),'brick'),('road',(46,51,66),'road'),('tile',(113,95,87),'tile'),('concrete',(77,88,104),'plaster')]:texture(*p)
def canvas(base=(20,29,49),size=(128,128)):return Image.new('RGB',size,base)
def txt(d,xy,t,n,fill):d.text(xy,t,font=font(n),fill=fill)
def city(im):
 d=ImageDraw.Draw(im);w,h=im.size
 for y in range(h):d.line((0,y,w,y),fill=(18+int(y/h*35),29+int(y/h*25),53+int(y/h*27)))
 for j in range(3):
  x=-10
  while x<w:
   bw=r.randrange(9,27); top=r.randrange(int(h*.15),int(h*.68)); col=[(47,57,80),(32,43,66),(22,32,51)][j];d.rectangle((x,top,x+bw,h),fill=col)
   for wy in range(top+5,h-2,8):
    for wx in range(x+3,x+bw-2,6):
     if r.random()<.55:d.rectangle((wx,wy,wx+2,wy+3),fill=r.choice(['#ba9a94','#7b9eb8','#d6b184','#546584']))
   x+=bw+2
 return d
im=canvas(size=(256,128));city(im);im.save(P/'sky.png')
im=canvas();d=city(im);d.rectangle((0,0,127,127),outline='#332b39',width=8);d.rectangle((7,7,120,120),outline='#867784',width=2);d.line((64,8,64,120),fill='#4b4153',width=5);d.line((8,85,120,85),fill='#4b4153',width=4)
for i in range(36):
 x=r.randrange(10,120);y=r.randrange(10,110);d.line((x,y,x-2,y+7),fill='#8498ad',width=1)
im.save(P/'window.png')
im=canvas((70,53,61));d=ImageDraw.Draw(im);d.rectangle((8,3,119,127),fill='#332c3c',outline='#8b7580',width=3);d.rectangle((15,10,112,116),fill='#50404d',outline='#725766',width=2);d.rectangle((27,22,100,59),fill='#3a3244',outline='#796573',width=2);txt(d,(33,30),'AFTER',14,'#f5c2ad');txt(d,(34,45),'HOURS',12,'#d9a2b9');d.rectangle((93,77,104,81),fill='#e4bb8e');im.save(P/'door.png')
for name,base,title,accent in [('shop','#283c4b','OPEN','#9bd5cf'),('neon','#342a45','LEX','#f1a3c9'),('shelves','#533e3d','PRESS','#e6b49e')]:
 im=canvas(base);d=ImageDraw.Draw(im);d.rectangle((4,5,123,123),outline='#756576',width=3);d.rectangle((9,12,118,35),fill='#171c30');txt(d,(15,13),title,18,accent)
 for yy in [43,68,93]:
  d.rectangle((8,yy,119,yy+20),fill='#1a2336',outline='#566172');
  for x in range(12,117,13):
   col=r.choice(['#8c6d83','#c29782','#4d7886','#b3a18a']);d.rectangle((x,yy+3,x+8,yy+15),fill=col);d.line((x+1,yy+5,x+6,yy+5),fill='#d5c0bb')
  d.line((8,yy+20,119,yy+20),fill='#a28b88',width=2)
 im.save(P/(name+'.png'))
def sprite(name,draw,size=(192,192)):
 im=Image.new('RGBA',size);d=ImageDraw.Draw(im);draw(d);im.save(P/(name+'.png'))
def desk(d):
 d.ellipse((11,171,183,190),fill=(0,0,0,60));d.polygon([(4,112),(166,112),(187,127),(20,127)],fill='#a37c69');d.rectangle((20,127,187,137),fill='#634a4b');d.polygon([(4,112),(20,127),(20,137),(4,122)],fill='#493944');d.rectangle((23,137,32,186),fill='#493a42');d.rectangle((169,137,178,186),fill='#493a42');d.rounded_rectangle((44,37,138,103),5,fill='#151e2b',outline='#927f8d',width=3);d.rectangle((50,43,132,97),fill='#36556c');txt(d,(65,59),'LEX',21,'#a9d6e0');d.line((56,88,122,88),fill='#7497ae');d.rectangle((86,103,96,114),fill='#242b3a');d.ellipse((70,111,112,119),fill='#34313d');d.polygon([(52,123),(123,123),(134,130),(43,130)],fill='#303744');d.rectangle((150,101,160,117),fill='#e2c4aa');d.arc((157,104,168,114),-70,80,fill='#e2c4aa',width=2)
def lamp(d):
 d.ellipse((67,174,125,188),fill='#302b36');d.rectangle((93,76,99,180),fill='#aa8b77');d.polygon([(66,31),(126,31),(147,82),(45,82)],fill='#cba87d');d.polygon([(66,31),(87,31),(79,82),(45,82)],fill='#9c766a');d.ellipse((45,75,147,89),fill='#f6d4a0');d.line((55,78,137,78),fill='#fff1cc',width=2)
def mag(d):
 d.ellipse((34,171,160,190),fill=(0,0,0,55));d.polygon([(34,55),(144,55),(158,176),(43,181)],fill='#d6b4aa');d.polygon([(30,48),(140,48),(153,171),(41,176)],fill='#88536f');txt(d,(40,53),'AFTER',20,'#f2d5c8');txt(d,(42,76),'HOURS',18,'#f2d5c8');d.ellipse((75,98,121,143),fill='#d6a68c');d.arc((62,88,136,155),180,355,fill='#e7ae86',width=8);txt(d,(48,146),'ICE SPICE',13,'#fff0dd');d.line((46,164,144,164),fill='#d9a2bd',width=2)
def plant(d):
 d.ellipse((62,175,132,190),fill=(0,0,0,55));d.polygon([(60,137),(134,137),(124,185),(72,185)],fill='#9a7167');d.ellipse((60,128,134,145),fill='#443b40');
 for x,y in [(40,54),(142,62),(91,20),(63,90),(125,102)]:
  d.line((97,137,x,y+15),fill='#547c72',width=4);d.ellipse((x-18,y-17,x+18,y+27),fill='#52766e');d.line((x,y-7,x,y+19),fill='#709188',width=2)
def chair(d):
 d.ellipse((43,174,151,189),fill=(0,0,0,50));d.rounded_rectangle((51,39,141,115),12,fill='#655571',outline='#927e98',width=3);d.polygon([(51,111),(140,111),(155,130),(36,130)],fill='#8b7189');d.rectangle((44,130,52,183),fill='#3e3746');d.rectangle((139,130,147,183),fill='#3e3746');d.rectangle((92,130,100,177),fill='#3e3746')
def bed(d):
 d.ellipse((3,174,190,190),fill=(0,0,0,50));d.rounded_rectangle((12,68,180,139),7,fill='#6a5264',outline='#a48a9a',width=3);d.polygon([(12,102),(159,102),(188,137),(25,137)],fill='#9c879e');d.polygon([(25,137),(188,137),(188,164),(25,164)],fill='#59495f');d.rounded_rectangle((20,103,72,123),6,fill='#d2b9b7');d.rectangle((30,164,40,184),fill='#332e3a');d.rectangle((173,164,183,184),fill='#332e3a')
def vending(d):
 d.rounded_rectangle((31,12,161,187),5,fill='#38636d',outline='#82b9bd',width=3);d.rectangle((42,27,149,47),fill='#1c3548');txt(d,(54,28),'NIGHT',20,'#b8e8e4');d.rectangle((42,52,127,143),fill='#152b40',outline='#a9c4ca',width=2)
 for y in [58,84,110]:
  for x in [48,67,86,105]:d.rounded_rectangle((x,y,x+11,y+20),2,fill=r.choice(['#a57690','#8ab7c5','#d8ad83','#7d9e8c']));d.line((x+1,y+3,x+10,y+3),fill='#d9d0ce')
 d.rectangle((134,65,150,99),fill='#283044');d.ellipse((138,70,146,78),fill='#addac2');d.rectangle((51,157,140,174),fill='#182d3e')
def sign(d):
 d.rectangle((92,64,100,187),fill='#635c72');d.rounded_rectangle((18,24,174,75),5,fill='#2d334c',outline='#e5a7c4',width=3);txt(d,(40,34),'RAINLINE',20,'#efb5d0');txt(d,(56,56),'DISTRICT',12,'#a9b9cf')
def streetlamp(d):
 d.rectangle((92,34,100,187),fill='#586477');d.line((96,36,133,36),fill='#738197',width=6);d.polygon([(121,28),(157,28),(168,42),(117,42)],fill='#9a8b81');d.rectangle((123,39,163,45),fill='#ffdbab')
def bench(d):
 for y in [73,90,107]:d.rounded_rectangle((10,y,182,y+11),3,fill='#927375',outline='#b6928b');d.polygon([(10,117),(181,117),(188,133),(4,133)],fill='#a18483');d.rectangle((24,132,34,184),fill='#465061');d.rectangle((158,132,168,184),fill='#465061')
def table(d):
 d.ellipse((9,90,183,126),fill='#b18b73',outline='#d1ab8e',width=3);d.ellipse((9,105,183,135),fill='#785c58');d.rectangle((89,132,103,181),fill='#5a4850');d.ellipse((59,177,134,188),fill='#493e49');d.ellipse((113,96,147,108),fill='#d2b7a4');d.rectangle((120,78,140,100),fill='#e1c5ad');d.arc((137,82,151,96),-80,80,fill='#e1c5ad',width=3)
def counter(d):
 d.rectangle((8,90,184,184),fill='#72545a',outline='#9b7977',width=3);d.polygon([(2,81),(178,81),(190,95),(8,95)],fill='#bb947c');d.rectangle((23,38,99,81),fill='#596474',outline='#a5a2a0',width=3);d.rectangle((33,44,89,65),fill='#22364b');d.rectangle((48,65,56,81),fill='#aaa4a3');d.rectangle((69,65,76,81),fill='#aaa4a3');d.rectangle((119,68,134,81),fill='#dcc0a8');d.rectangle((143,61,157,81),fill='#c9a78e')
for n,f in [('desk',desk),('lamp',lamp),('mag',mag),('plant',plant),('chair',chair),('bed',bed),('vending',vending),('sign',sign),('streetlamp',streetlamp),('bench',bench),('table',table),('counter',counter)]:sprite(n,f)
