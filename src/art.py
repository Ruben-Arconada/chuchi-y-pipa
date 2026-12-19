"""Original 2:1 pixel artwork. Draw at half resolution, export at panel size."""
from PIL import Image,ImageDraw,ImageFont
from random import Random
from math import sin
from pathlib import Path
import os
rng=Random(87)
assets={}
def new(w,h):
 global im,d
 im=Image.new("RGBA",(w,h)); d=ImageDraw.Draw(im)
def save(name):
 assets[name]=im.resize((im.width*2,im.height*2),0)
def r(x,y,w,h,c):d.rectangle((x,y,x+w-1,y+h-1),c)
def o(x,y,w,h,c):d.ellipse((x,y,x+w-1,y+h-1),c)
def p(pts,c):d.polygon(pts,c)
def box(x,y,w,h,b,c):d.rounded_rectangle((x,y,x+w-1,y+h-1),b,c)
def heart(x,y,c,sz=1):
 for j,row in enumerate(('01100110','11111111','11111111','11111111','01111110','00111100','00011000')):
  for i,t in enumerate(row):
   if t=='1':r(x+i*sz,y+j*sz,sz,sz,c)
def daisy(x,y,c):
 r(x,y-2,1,5,c);r(x-2,y,5,1,c);r(x-1,y-1,3,3,c);r(x,y,1,1,'#ffb238')
def meadow():
 new(240,136)
 for y,c in enumerate(['#79cafa','#89d5ff','#9be1ff','#b3edff','#caf6fa','#e3ffff']):
  r(0,y*10,240,136,c)
 for x,y,s in [(26,35,5),(61,28,3),(121,35,4),(160,31,5),(206,25,4),(92,21,2),(4,18,4)]:
  for i,c in [(2,'#d7f5ff'),(0,'#fffefa')]:
   for a,b,w in [(-3,0,2),(-2,-1,3),(0,-2,4),(2,0,3),(4,1,1)]:
    o(x+a*s-w*s//2,y+b*s//2+i,w*s,w*s//2+2,c)
   r(x-4*s,y+s+i,8*s,2,c)
  r(x-5*s,y+s+2,3*s,1,'#fffefa')
 for b,pre,co in [(49,3,'#87cfcd'),(54,0,'#6abfb3'),(61,1,'#79c893')]:
  for x in range(0,240,2):
   y=int(b+4*sin(x/15+pre)+3*sin(x/9+pre))
   r(x,y,2,70,co)
 for x in range(0,240,4):
  y=rng.randint(53,59)+int(3*sin(x/9))
  h=rng.randint(4,11)
  o(x-4,y-h//2,11,h+6,'#65b994')
  o(x-3,y-h//2,8,h,'#8bd68a')
 for x in range(240):
  y=56+int(3*sin(x/20));r(x,y,1,90,'#c4ea82');r(x,y+3,1,90,'#a3dd79')
 for y in [58,64]:
  r(0,y,240,4,'#c3875d');r(0,y,240,3,'#f3bf80');r(0,y,240,1,'#ffe4a0')
 for x in range(3,240,17):
  box(x,54,6,16,2,'#ae7757');box(x,53,5,15,2,'#ffd392');r(x+1,54,1,13,'#fff0bb')
  for y in (59,65):r(x+3,y,1,1,'#cb885c')
 for flip in [False,True]:
  def X(v):return 239-v if flip else v
  def branch(points,c):p([(X(x),y) for x,y in points],c)
  branch([(0,17),(14,22),(12,34),(25,22),(26,26),(14,41),(15,68),(23,73),(0,75)],'#905361')
  branch([(0,18),(11,24),(9,45),(12,66),(16,71),(0,72)],'#b87356')
  branch([(1,32),(4,42),(4,63),(1,68)],'#d99461')
  for x,y,w in [(4,31,35),(17,24,30),(30,14,30),(43,7,24),(51,0,21),(4,65,21),(17,71,22),(25,73,14)]:
   for j,c in [(0,'#46977a'),(-3,'#5bb66e'),(-7,'#88d85f'),(-10,'#b3e864')]:
    o(X(x)-w//2,y+j-w//2,w,w,c)
   for k in range(6):
    xx=X(x+rng.randrange(-w//3,w//3)); yy=y+rng.randrange(-w//2,w//4)
    r(xx,yy,2,2,rng.choice(['#c8f76a','#6ac865','#97e46a']))
  for x,y in [(8,19),(28,22),(15,31),(6,60),(20,69)]:
   o(X(x)-3,y-3,6,6,'#e56a49');o(X(x)-3,y-3,5,4,'#ff9569');r(X(x)-2,y-2,2,1,'#ffedab');r(X(x),y-5,1,2,'#885146')
 for x in range(240):
  y=72+int(4*sin(x/25));r(x,y,1,90,'#d2f083');r(x,y+3,1,90,'#b5e874');r(x,y+19,1,90,'#94d870')
 for k in range(157):
  x=rng.randrange(240);y=rng.randrange(70,113)
  c=rng.choice(['#eff892','#89ce66','#71c278'])
  r(x,y,rng.randrange(2,7),1,c);r(x+1,y-1,1,1,c)
  if (x<37 or x>202 or 94<x<146) and k%3==0:
   r(x,y-3,1,4,'#5cb570')
   daisy(x,y-4,rng.choice(['#fff9e3','#ff95a4','#fff9de','#fffca4']))
 global grass
 grass=im.crop((32,86,208,97)).resize((352,22),0)
 for x in [63,177]:
  o(x-29,87,58,8,'#75bf67');o(x-22,89,44,5,'#619f66')
 o(104,91,32,5,'#7dc269')
 save('meadow')
meadow()
ink='#492f46';cream='#fff4d8';white='#fffdf3'
def bunny(pose):
 new(64,68)
 pink='#ffb3cf';rose='#ed739c';light='#ffdaea';milk='#fff5ed'
 up=pose=='up'
 # Fluffy tail and haunches.
 for x,y,size in ((9,55,10),(5,59,10),(11,61,10)):
  o(x-size//2,y-size//2,size,size,ink)
 for x,y in ((9,55),(5,59),(11,61)):
  o(x-3,y-3,7,7,milk)
 o(12,40,40,27,ink);o(14,42,36,23,rose);o(16,43,32,21,pink)
 o(20,47,24,18,milk)
 for x in (11,38):
  box(x,57,15,11,5,ink);box(x+2,59,11,7,3,milk)
  o(x+5,61,5,4,'#ffa6b9')
  for dx in (4,7,10):r(x+dx,60,1,1,rose)
 for x in (17,38):
  y=49
  if x==38 and pose=='wave':x,y=48,42
  o(x,y,10,12,ink);o(x+2,y+2,6,8,milk)
  if y==42:o(x+3,y+4,4,4,'#ff9b96')
 # Two long, independently shaped ears. The outer one bends when he waves.
 y=0 if up else 1
 bend=pose in ('wave','joy')
 for a,c in [(0,ink),(2,light),(5,'#ff86ab')]:
  box(35+a,2+y+a,15-2*a,31-2*a,7-a,c)
  box(13+a,4+y+a+(4 if bend else 0),15-2*a,30-2*a-(4 if bend else 0),7-a,c)
  if bend:box(6+a,8+y+a,21-2*a,13-2*a,6-a,c)
  else:box(10+a,3+y+a,17-2*a,18-2*a,7-a,c)
 r(40,5+y,4,1,milk);r(37,8+y,1,5,milk)
 # Cheeks and little heart-shaped cream muzzle.
 box(7,19+y,50,32,15,ink);box(5,31+y,54,19,10,ink)
 box(9,21+y,46,28,13,light);box(7,32+y,50,16,8,pink)
 box(11,23+y,42,26,12,pink)
 o(19,38+y,16,11,milk);o(29,38+y,16,11,milk);r(24,44+y,16,5,milk)
 box(23,24+y,5,2,1,milk);r(19,26+y,3,2,milk)
 for x in (17,39):
  if pose in ('blink','joy'):
   if pose=='joy':r(x+2,34+y,5,2,ink);r(x,36+y,3,2,ink);r(x+6,36+y,3,2,ink)
   else:r(x+1,36+y,7,2,ink)
  else:
   box(x,31+y,8,10,4,ink);r(x+1,33+y,3,3,white);r(x+5,37+y,2,2,white)
   r(x+2,39+y,3,1,'#a35878')
 for x in (11,44):
  box(x,40+y,9,4,2,'#ff7495')
  r(x+2,41+y,1,2,'#ffd3c4');r(x+5,41+y,1,2,'#ffd3c4')
 r(30,39+y,4,2,ink);r(31,41+y,2,2,ink)
 if pose=='joy':
  box(28,42+y,8,6,2,ink);r(30,45+y,4,2,'#ff7889')
 else:
  r(28,43+y,3,1,ink);r(33,43+y,3,1,ink)
  r(27,42+y,1,1,ink);r(36,42+y,1,1,ink)
 # Chuchi keeps his turquoise accent as a bow.
 for x in (23,33):
  box(x,50,8,8,2,ink);box(x+1,51,6,6,2,'#36cabb');r(x+2,52,3,1,'#acfff4')
 o(28,50,8,8,ink);o(30,52,4,4,'#ffce50');r(31,52,2,1,milk)
 save('0'+pose)
def kitten(pose):
 new(64,56)
 fur,light,shade,stripe,collar='#c7abff','#e0ceff','#9d79dc','#8659b4','#f67595'
 # tails
 t=pose=='up'
 for x,y,w,h in [(0,33-t*3,11,15),(3,39-t*3,12,11),(9,43,13,9)]:
  o(x,y,w,h,ink)
 for x,y,w,h in [(2,35-t*3,7,11),(5,40-t*3,9,8),(9,45,13,5)]:
  o(x,y,w,h,fur)
 o(2,35-t*3,7,6,cream);r(5,42-t*3,5,2,stripe)
 # haunches, belly and paws
 o(12,31,40,24,ink);o(14,32,36,21,shade);o(16,31,32,20,fur)
 o(21,37,22,17,cream)
 for x in (14,38):
  box(x,47,13,9,4,ink);box(x+2,49,9,5,2,cream)
  r(x+5,52,1,2,'#f8c5a5')
 for x in (18,39):
  y=38 if pose!='wave' or x==18 else 31
  o(x if y==38 else 47,y,9,11,ink)
  o(x+2 if y==38 else 49,y+2,5,7,cream)
  if y==31:o(50,36,3,3,'#ff9b96')
 box(21,34,22,8,3,ink);box(23,36,18,4,2,collar)
 o(28,38,8,8,ink);o(29,39,6,6,'#ffc347');r(30,40,3,2,'#fff699');r(31,43,2,2,'#a66442')
 # head
 y=1 if pose=='up' else 2
 def ear(pts,c):
  p([(x,z+y) for x,z in pts],c);p([(63-x,z+y) for x,z in pts],c)
 ear([(7,21),(9,4),(11,0),(15,0),(26,9)],ink)
 ear([(9,20),(11,5),(12,2),(14,2),(25,11)],light)
 ear([(12,17),(13,5),(22,12)],'#f78283')
 ear([(13,17),(14,8),(19,13)],'#ffb6a2')
 box(7,6+y,50,31,14,ink);box(5,16+y,54,19,9,ink)
 box(9,8+y,46,27,12,light);box(7,17+y,50,16,8,fur)
 box(11,10+y,42,25,11,fur);box(18,25+y,29,10,5,cream)
 for x,z in [(24,5),(30,8),(36,5)]:
  box(x,8+y,4,z,2,stripe)
 for x in (8,51):
  r(x,19+y,5,2,stripe);r(x,23+y,5,2,stripe)
 for x in (19,40):
  if pose in ('blink','joy'):
   r(x-1,22+y,7,2,ink)
   if pose=='joy':r(x,20+y,5,2,ink);r(x+1,22+y,3,2,fur)
  else:
   box(x,18+y,6,8,2,ink);r(x+1,19+y,2,3,white);r(x+3,24+y,2,1,'#986065')
 for x in (14,43):
  box(x,26+y,7,3,1,'#ff8c80');r(x+2,26+y,1,2,'#ffd0a2');r(x+5,26+y,1,2,'#ffd0a2')
 r(30,24+y,4,2,ink);r(31,26+y,2,2,ink)
 if pose=='joy':
  box(28,27+y,8,6,2,ink);r(30,30+y,4,2,'#ff7889')
 else:
  for x in (28,33):r(x,28+y,3,1,ink)
  for x in (27,36):r(x,27+y,1,1,ink)
 # pink flower pin
 for x,z in ((15,8),(11,12),(19,12),(13,16),(18,16)):o(x-4,y+z-4,8,8,ink)
 for x,z in ((15,8),(11,12),(19,12),(13,16),(18,16)):o(x-3,y+z-3,6,6,'#ff87ae')
 o(12,y+9,7,7,'#ac475e');o(13,y+10,5,5,'#ffdc62');r(14,y+11,2,1,white)
 im.paste(im.transpose(Image.Transpose.FLIP_LEFT_RIGHT))
 save('1'+pose)
for character in (bunny,kitten):
 for pose in ('idle','up','blink','joy','wave'):character(pose)
def icon(kind):
 new(20,20)
 if kind=='fruit':
  for n,c in [(0,ink),(2,'#ee4555')]:
   p([(2+n,6+n),(5+n,4+n),(15-n,4+n),(18-n,6+n),(18-n,11),(12-n,18-n),(8+n,18-n),(2+n,11)],c)
  box(5,6,10,7,3,'#ff7370')
  for x,y in [(6,8),(11,9),(14,11),(9,13)]:r(x,y,1,2,'#ffec93')
  p([(4,1),(8,2),(10,0),(12,2),(16,1),(15,5),(17,7),(12,7),(10,9),(8,7),(3,7),(5,5)],ink)
  p([(6,3),(10,5),(11,2),(11,5),(14,3),(13,6),(10,7),(7,6)],'#82d953')
 if kind=='ball':
  o(0,0,20,20,ink);o(2,2,16,16,'#3bbadd')
  p([(2,9),(5,4),(10,2),(13,3),(10,7),(10,10),(5,9)],white)
  p([(2,10),(6,8),(10,9),(9,13),(6,16),(4,14)],'#ff7461')
  p([(11,9),(14,3),(17,7),(17,11),(12,10)],'#ffcf48')
  p([(10,11),(16,12),(13,16),(8,17)],white)
  o(7,6,6,6,ink);o(8,7,4,4,'#ffda56');r(4,6,2,3,white)
 if kind=='love':
  heart(2,4,ink,2);heart(2,2,ink,2);heart(0,3,ink,2);heart(4,3,ink,2)
  heart(2,3,'#e23767',2);heart(3,4,'#ff7b99');heart(9,4,'#ff7b99')
  r(4,5,3,2,white);r(4,7,2,1,white)
 if kind=='sun':
  for x,y in [(1,9),(17,9),(9,1),(9,17),(3,3),(15,3),(3,15),(15,15)]:r(x,y,2,2,'#ef8c31')
  o(4,4,12,12,'#ef8032');o(5,5,10,10,'#ffda52');r(7,6,3,2,white)
 save(kind)
for k in ('fruit','ball','love','sun'):icon(k)
for k in range(6):
 new(34,40)
 a=min(k,3)
 r(16,22-4*a,2,11+4*a,'#366857')
 for i in range(a+1):
  x,y=7,19-4*i
  for j in (0,1):
   u=x+10*j
   box(u,y-j,10,6,2,'#365655');box(u+1,y+1-j,8,4,2,'#63c055')
   r(u+2,y+1-j,4,1,'#c4ed61')
 if k>=3:
  for s,c in [(0,ink),(2,['#ff7292','#ffd443','#af90ff'][k-3])]:
   for x,y in [(17,6),(11,10),(22,10),(13,15),(20,15)]:o(x-6+s,y-6+s,12-2*s,12-2*s,c)
  o(12,6,10,10,ink);o(13,7,8,8,'#fff093');r(15,9,1,3,ink);r(18,9,1,3,ink)
 p([(6,28),(27,28),(24,39),(9,39)],ink);p([(8,29),(25,29),(23,37),(10,37)],'#da7552')
 box(4,25,26,7,2,ink);r(6,27,22,3,'#ffad6e');r(7,27,19,1,'#ffdf96');heart(13,31,'#fff0c1')
 save('pot'+str(k))
# Reusable panels, designed for opaque bitmap text on a solid fill.
for w,h,b,key,c in [(230,32,8,'prompt','#fff9df'),(88,32,8,'sunBox','#fff9df'),(94,32,8,'hearts','#fff9df'),(88,24,6,'pink','#ffc6de'),(88,24,6,'purple','#eedaff'),(72,28,5,'counter','#fff9df')]:
 new(w//2,h//2)
 box(0,0,w//2,h//2,b//2,ink);box(1,1,w//2-2,h//2-3,b//2-1,c)
 save(key)
for key,c,shade,hi in [('peach','#ffcf98','#ed915f','#ffecd2'),('blue','#a8e8ff','#60b6de','#e0f9ff'),('rose','#ffbbd5','#ea80a6','#ffe2ed'),('ivory','#fff4ce','#e8bd8b','#fffdf1'),('green','#b6efaf','#6fc195','#e6ffd9')]:
 new(76,25)
 box(0,0,76,25,6,ink);box(1,1,74,23,5,shade);box(1,1,74,20,5,hi);box(2,3,72,18,4,c)
 r(5,2,9,1,white);r(3,4,2,1,white)
 save(key)
new(12,11);heart(2,3,ink);heart(2,1,ink);heart(1,2,ink);heart(3,2,ink);heart(2,2,'#d9b795')
save('empty')
heart(2,2,'#f1436c');r(3,3,2,2,white);save('full')
new(10,9);heart(1,2,ink);heart(1,0,ink);heart(0,1,ink);heart(2,1,ink);heart(1,1,'#ff577b');r(2,2,2,1,white);save('small')
new(8,9);r(3,0,2,9,'#fffae2');r(0,3,8,2,'#fffae2');r(2,2,4,4,'#fffae2');r(3,3,2,2,'#ffcf33');save('star')
new(14,9)
p([(0,0),(13,0),(7,8),(6,8)],ink);p([(3,1),(10,1),(7,5),(6,5)],'#ffea90');save('arrow')
new(18,19)
for x in (2,10):
 box(x,0,6,11,3,ink);box(x+2,2,2,7,1,'#ff9ab9')
box(0,7,18,12,5,ink);box(2,9,14,8,4,'#ffb3cf')
for x in (5,11):r(x,11,2,4,ink)
r(8,14,2,1,ink);save('note0')
new(18,19);box(0,4,17,15,4,ink);box(2,6,13,11,3,'#c7abff');r(4,8,3,8,ink);r(10,8,3,8,ink)
p([(0,8),(2,0),(8,6),(15,0),(16,8)],ink);p([(2,7),(3,3),(7,7),(13,3),(14,7)],'#c7abff')
save('note1')

def extras():
 assets['grass']=grass
 new(58,8)
 o(0,0,58,8,'#75bf67');o(7,2,44,5,'#619f66')
 save('shadow')
 # Two paws wrap around each other as their cheeks touch.
 new(35,17)
 for x,c in [(0,'#ffb3cf'),(12,'#c7abff')]:
  y=0 if x==0 else 5
  box(x,y,23,11,5,ink);box(x+2,y+2,19,7,3,c)
  a=14 if x==0 else 12
  o(a,y,10,11,ink);o(a+2,y+2,6,7,cream)
  r(a+3,y+4,3,2,'#ffafbb')
 save('embrace')

def raised(w,h,key,face,edge,highlight):
 new(w,h)
 box(0,0,w,h,7,ink);box(1,1,w-2,h-2,6,edge)
 box(1,1,w-2,h-5,6,highlight);box(2,3,w-4,h-7,5,face)
 r(4,2,6,1,white)
 save(key)

def desktop():
 rose=('#ffbed4','#de78a4','#ffe6f3')
 blue=('#a4e7ff','#5bb6d7','#e3ffff')
 yellow=('#ffe2a5','#ea9363','#fff6cf')
 mint=('#aff2ca','#5abe97','#e9ffdd')
 ivory=('#fff9e4','#d6ae9f','#fffefd')
 raised(22,22,'house',*yellow)
 # Little cottage with a pink roof.
 box(5,9,12,9,1,ink);r(6,10,10,7,white)
 r(14,4,2,5,ink)
 p([(2,10),(10,3),(11,3),(19,10),(19,12),(16,12),(11,8),(10,8),(5,12),(2,12)],ink)
 p([(4,10),(10,5),(11,5),(17,10),(16,10),(11,7),(10,7),(5,10)],'#ff688e')
 box(9,12,4,5,1,ink);r(10,13,2,4,'#e56a87')
 r(7,12,1,2,'#83cef1');r(14,12,1,2,'#83cef1')
 save('house')
 raised(86,87,'tileGame',*rose);raised(86,87,'tileCalc',*blue)
 # A pocket calculator icon.
 new(40,50)
 box(1,0,38,50,6,ink);box(3,2,34,46,5,'#9475c8');box(3,2,34,43,5,'#ecd7ff')
 box(6,5,28,12,3,ink);box(8,7,24,8,2,'#e1ffed')
 for x in (11,24):r(x,9,2,3,ink)
 r(16,12,5,1,ink);r(15,11,1,1,ink);r(21,11,1,1,ink)
 for yy in (19,27,35):
  for xx in (6,16,26):
   if xx==26 and yy==35:continue
   height=15 if xx==26 and yy==27 else 7
   box(xx,yy,8,height,2,ink);box(xx+1,yy+1,6,height-2,1,'#ff93b9' if xx==26 else '#fff4bd' if yy==19 else white)
   if height==15:
    r(xx+2,yy+5,4,1,ink);r(xx+2,yy+8,4,1,ink)
 save('pocket')
 new(240,136)
 r(0,0,240,136,'#a793d8')
 for yy in range(1,136,6):
  for xx in range(1+yy%4,240,6):r(xx,yy,1,1,'#c9b8ee')
 box(28,3,208,28,6,ink);box(29,4,206,26,5,'#ccd5a5');box(29,6,206,24,5,'#f3ffe2')
 save('desk')
 for name,palette in [('number',ivory),('operation',yellow),('reset',rose),('erase',blue)]:
  raised(44,23,name,*palette)
 raised(91,23,'zero',*ivory);raised(44,48,'equals',*mint)
 d2=ImageDraw.Draw(assets['erase'])
 d2.line([(29,20),(39,10),(58,10),(58,30),(39,30),(29,20)],fill=ink,width=3,joint='curve')
 for i in (-1,1):d2.line([(47+i*4,16),(47-i*4,24)],fill=ink,width=3)

def bookshelf():
 rose=('#ffc4da','#dc7aa1','#fff1f8')
 ice=('#abebff','#65b2dd','#ebfcff')
 mint=('#adf3c8','#5abe97','#e9ffdd')
 honey=('#ffe2a5','#ea9363','#fff6cf')
 ivory=('#fffbeb','#dfb786','#fffefa')
 lilac=('#e2d3ff','#a086d1','#f5efff')
 raised(86,87,'tileRead',*mint)
 raised(25,33,'menuArrow',*honey)
 p([(6,7),(11,6),(21,15),(21,17),(11,26),(6,25),(6,21),(12,16),(6,11)],ink)
 p([(8,8),(10,8),(19,16),(10,24),(8,24),(8,22),(14,16),(8,10)],'#ff7794')
 save('menuArrow')
 assets['menuBack']=assets['menuArrow'].transpose(Image.Transpose.FLIP_LEFT_RIGHT)
 # Open storybook, pink cloth binding and ribbon.
 new(63,49)
 for mirror in (False,True):
  def page(points,c):p([(62-x if mirror else x,y) for x,y in points],c)
  page([(31,10),(15,5),(2,6),(0,9),(0,41),(2,43),(19,43),(28,47),(31,47)],ink)
  page([(31,12),(15,7),(2,9),(2,41),(19,41),(28,45),(31,45)],'#ff819e')
  page([(31,10),(20,4),(12,3),(4,4),(4,39),(19,39),(30,43),(31,43)],ink)
  page([(30,12),(20,6),(11,5),(6,6),(6,37),(19,37),(30,41)],'#ffe1b4')
  page([(30,11),(20,6),(11,5),(6,6),(6,34),(19,34),(30,38)],'#fffbe6')
  for y in (26,30):
   page([(10,y),(18,y),(25,y+2),(25,y+3),(18,y+1),(10,y+1)],'#b398bb')
 heart(10,10,'#ee5580',2);r(13,12,3,2,white)
 o(40,11,11,11,'#ffb03d');o(41,12,9,9,'#ffde52')
 for x,y in [(38,15),(52,15),(44,8),(44,22)]:r(x,y,2,2,'#ef9352')
 p([(40,34),(47,33),(47,48),(43,45),(40,48)],ink)
 p([(41,35),(46,34),(46,45),(43,43),(41,45)],'#fa5c7f')
 save('storyBook')
 # Bright two-choice activity, with one large plain reading area.
 new(240,136)
 for i,c in enumerate(('#89d8ff','#a6e5ff','#bdefff','#dcf6ff')):r(0,20*i,240,136,c)
 for x,y in ((-3,35),(199,31),(94,76)):
  for xx,yy,w in ((0,6,16),(9,2,19),(22,0,20),(35,5,16)):o(x+xx,y+yy,w,13,'#fffefa')
  box(x+3,y+10,45,9,4,'#fffefa')
 for x in range(240):
  y=int(88+5*sin(x/25))
  r(x,y,1,136,'#83cea2');r(x,y+3,1,136,'#cff19c');r(x,y+9,1,136,'#a9df83')
 for x,y in [(5,93),(18,100),(223,91),(231,104),(113,105),(127,99),(11,108)]:
  daisy(x,y,white if x%2 else '#ffb8d5')
 for x,y in [(35,9),(202,19),(9,61),(229,57),(22,24),(217,28)]:
  r(x-1,y,3,1,white);r(x,y-1,1,3,white)
 box(43,2,154,29,8,ink);box(44,3,152,26,7,'#fffbea')
 save('readSky')
 raised(31,23,'caseButton',*lilac)
 raised(87,57,'choice',*ivory)
 raised(87,57,'found',*mint)
 raised(65,25,'splitButton',*rose)
 raised(27,25,'readBack',*honey)
 p([(18,4),(6,12),(18,20),(18,15),(12,12),(18,9)],ink);save('readBack')
 raised(78,25,'nextButton',*mint)
 p([(64,5),(74,12),(64,19),(64,15),(69,12),(64,9)],ink);save('nextButton')
 raised(55,25,'listenButton',*ice)
 assets['silentButton']=assets['listenButton'].copy()
 r(8,10,4,5,ink);p([(10,11),(16,6),(16,18),(10,14)],ink)
 d.arc((12,8,20,16),-54,54,fill=ink,width=2)
 d.arc((10,5,24,19),-48,48,fill=ink,width=2)
 save('listenButton')

def storybook():
 rose=('#ffc4da','#dc7aa1','#fff1f8')
 ice=('#abebff','#65b2dd','#ebfcff')
 mint=('#adf3c8','#5abe97','#e9ffdd')
 honey=('#ffe2a5','#ea9363','#fff6cf')
 lilac=('#e2d3ff','#a086d1','#f5efff')
 raised(86,87,'tileStories',*honey)
 raised(31,32,'bigBlock',*rose)
 raised(28,28,'littleBlock',*honey)
 raised(65,25,'shelfButton',*rose)
 raised(78,25,'endButton',*mint)
 heart(53,8,'#e94d82');save('endButton')
 # Three covers, each with a small cloth spine and a tab at the top.
 for i,palette in enumerate([ice,rose,lilac]):
  main,edge,lit=palette
  raised(74,102,'cover'+str(i),*palette)
  r(4,3,2,94,edge);r(6,3,1,94,lit)
  box(11,10,57,51,6,edge);box(11,9,57,50,6,'#fffbed')
  box(14,79,51,13,6,lit)
  p([(51,1),(60,1),(60,17),(56,14),(51,17)],ink)
  p([(52,1),(59,1),(59,15),(56,12),(52,15)],'#ff668b')
  save('cover'+str(i))
 new(234,77)
 box(0,0,234,77,8,ink);box(1,1,232,75,7,'#cea16d')
 box(1,1,232,73,7,'#fffced')
 box(4,4,50,66,5,'#ffedcd')
 for y in range(7,70,5):r(57,y,1,3,'#e5bf89')
 save('bookPage')
 # A small golden key and a keepsake photo for the treasure hunt.
 new(56,46)
 for width,c in ((11,ink),(7,'#fbad30'),(4,'#ffe870')):
  d.line([(19,16),(43,38)],fill=c,width=width)
  d.line([(35,29),(40,23)],fill=c,width=width)
  d.line([(41,35),(47,29)],fill=c,width=width)
 o(4,2,28,28,ink);o(6,4,24,24,'#ffb331');o(6,4,22,22,'#ffdf55')
 o(11,9,14,14,ink);o(13,11,10,10,'#ffedcd')
 r(9,9,2,3,white);r(12,7,5,2,white)
 save('pic_llave')
 new(56,46)
 box(1,1,54,44,3,ink);box(3,3,50,40,1,white);r(5,5,46,30,'#a8e8fd');r(5,29,46,6,'#97e384')
 for i in range(2):
  pose=assets[str(i)+'joy'].resize((24,26),0)
  im.alpha_composite(pose,(5+22*i,9))
 heart(24,36,'#ff6287')
 save('pic_foto')

def counting():
 # Wooden abacus with three rows of coloured beads.
 raised(86,87,'tileCount','#e1cdfd','#a086d1','#f5efff')
 new(60,51)
 box(2,2,56,46,5,ink);box(4,4,52,42,3,'#ec895d')
 box(4,4,52,39,3,'#ffc177');r(7,4,46,1,'#fff6bf')
 box(8,8,44,33,1,ink);box(9,9,42,31,1,'#fff9e4')
 for y,j,face,low in [(14,1,'#ff8aaa','#de517f'),(24,2,'#83deff','#539edc'),(34,3,'#8de6b3','#43b28d')]:
  r(9,y-1,42,2,ink)
  for n in range(4):
   x=10+n*8+(8 if n>=j else 0)
   box(x,y-5,8,10,3,ink);box(x+1,y-4,6,8,2,low)
   box(x+1,y-4,6,6,2,face);r(x+2,y-3,2,2,white)
 for x in (4,46):
  box(x,45,10,5,1,ink);r(x+1,46,8,2,'#ec895d')
 save('abacus')
 raised(152,64,'countTray','#fffbee','#dbb584','#fffefa')
 for key,palette in [
  ('Answer',('#fff6c9','#eda862','#fffdef')),
  ('Solved',('#affece','#55b598','#e8ffdd')),
  ('Retry',('#e0d6ed','#a488bc','#fff5ff'))]:
  raised(79,31,'count'+key,*palette)
 raised(30,31,'countBack','#ffcf98','#ed915f','#ffecd2')
 p([(19,5),(8,13),(8,16),(19,23),(19,18),(14,14),(19,10)],ink);save('countBack')
 raised(30,31,'countNext','#aff2ca','#5abe97','#e9ffdd')
 p([(10,5),(21,13),(21,16),(10,23),(10,18),(15,14),(10,10)],ink);save('countNext')
