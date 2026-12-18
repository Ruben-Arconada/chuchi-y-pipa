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
 for x in [63,177]:
  o(x-29,87,58,8,'#75bf67');o(x-22,89,44,5,'#619f66')
 o(104,91,32,5,'#7dc269')
 save('meadow')
meadow()
ink='#492f46';cream='#fff4d8';white='#fffdf3'
def kitten(k,pose):
 new(64,56)
 fur,light,shade,stripe,collar,line=(
 ('#ffb44d','#ffda7c','#ee8445','#c76437','#32bfbb','#237584'),
 ('#c7abff','#e0ceff','#9d79dc','#8659b4','#f67595','#b3486c'))[k]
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
 if k:
  # pink flower pin
  for x,z in ((15,8),(11,12),(19,12),(13,16),(18,16)):o(x-4,y+z-4,8,8,ink)
  for x,z in ((15,8),(11,12),(19,12),(13,16),(18,16)):o(x-3,y+z-3,6,6,'#ff87ae')
  o(12,y+9,7,7,'#ac475e');o(13,y+10,5,5,'#ffdc62');r(14,y+11,2,1,white)
  im.paste(im.transpose(Image.Transpose.FLIP_LEFT_RIGHT))
 save(str(k)+pose)
for k in range(2):
 for pose in ('idle','up','blink','joy','wave'):kitten(k,pose)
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
for w,h,b,key,c in [(230,32,8,'prompt','#fff9df'),(88,32,8,'sunBox','#fff9df'),(94,32,8,'hearts','#fff9df'),(88,24,6,'orange','#ffdd8e'),(88,24,6,'purple','#eedaff'),(72,28,5,'counter','#fff9df')]:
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
for k,c in enumerate(('#ffb44d','#c7abff')):
 new(18,19);box(0,4,17,15,4,ink);box(2,6,13,11,3,c);r(4,8,3,8,ink);r(10,8,3,8,ink)
 p([(0,8),(2,0),(8,6),(15,0),(16,8)],ink);p([(2,7),(3,3),(7,7),(13,3),(14,7)],c)
 save('note'+str(k))
