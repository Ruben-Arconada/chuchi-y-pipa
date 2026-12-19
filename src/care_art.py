"""Layered 2x pixel sprites. Clothes and plushies are shared between poses."""
import art
from art import new, save, r, o, box, p, heart, daisy, ink, white, cream, assets as A, raised
from PIL import Image

fabrics=[('#33c9b9','#198086','#adfff1'),('#ff779a','#c84374','#ffe0df'),
         ('#5ab1ff','#4660b5','#dcefff'),('#ffc94f','#dc7138','#fff5a8'),('#b897ff','#7850bb','#ffe6ff')]
pink=('#ffb3cf','#ffdaea','#ed739c','#cc5485')
lilac=('#c7abff','#e0ceff','#9d79dc','#8659b4')
common=[('#ffe7b0','#fff8db','#eba45a','#b06c48'),('#df9362','#ffc693','#bd6251','#9d4b44'),('#82e3d3','#bcffdb','#4ca8a7','#308286')]
def palettes():
 for pet,(base,other) in enumerate([(pink,lilac),(lilac,pink)]):
  for i,tints in enumerate([base]+common+[other]):
   new(20,20)
   o(0,0,20,20,ink);o(1,1,18,18,tints[2]);o(2,1,16,15,tints[0]);o(4,4,5,4,tints[1])
   save('fur%d%d'%(pet,i))
   if i==0:continue
   def rgb(c):return bytes.fromhex(c[1:])
   swap={tuple(rgb(a))+(255,):tuple(rgb(b))+(255,) for a,b in zip(base,tints)}
   for pose in ['idle','up','wave','blink','joy']:
    src=A[str(pet)+pose]
    out=src.copy()
    out.putdata([swap.get(v,v) for v in src.getdata()])
    A[str(pet)+pose+str(i)]=out
def wardrobe():
 for i,(fg,shade,hi) in enumerate(fabrics):
  new(20,20)
  box(1,1,18,18,5,ink);box(2,2,16,16,4,shade);box(2,2,16,13,4,fg);box(4,4,5,2,1,hi)
  save('fabric'+str(i))
  for pet in (0,1):
   for j in range(5):
    # Shared 64 x 56 tile is anchored to the feet of either sibling.
    new(64,56)
    y=38
    if not j:
     if pet:
      box(23,37,18,3,1,fg)
      o(28,38,8,8,ink);o(29,39,6,6,'#ffc347');r(30,40,3,2,'#fff699');r(31,43,2,2,'#a66442')
     else:
      for x in (23,33):
       box(x,38,8,8,2,ink);box(x+1,39,6,6,2,fg);r(x+2,40,3,1,hi)
      o(28,38,8,8,ink);o(30,40,4,4,'#ffce50');r(31,40,2,1,white)
    else:
     # Sleeves and paws. Tops are rounded below the cheeks.
     box(14,y,36,13,5,ink);box(16,y+1,32,8,3,shade)
     box(20,y,24,14,4,ink);box(22,y+1,20,11,2,fg)
     for x in (15,41):
      o(x,42,8,8,ink);o(x+1,43,6,6,cream)
     if j==1:
      for yy in (41,46):r(23,yy,18,2,hi)
      r(23,49,18,1,shade)
      # jaunty beret
      box(15,0,26,10,5,ink);box(16,1,24,8,4,shade);o(16,1,19,6,fg)
      box(21,6,21,5,2,ink);r(23,7,17,2,fg);r(20,3,6,1,hi)
     if j==2:
      box(23,39,18,8,2,hi)
      for x in (24,36):
       r(x,39,4,6,shade);r(x,39,3,6,fg);r(x+1,42,2,2,ink);r(x+1,42,1,1,'#ffef9f')
      r(24,44,16,6,fg);box(28,45,8,5,2,shade);r(29,46,6,2,hi)
      box(19,1,24,10,5,ink);box(21,2,20,8,4,fg);r(25,4,5,2,hi)
      box(11,7,31,5,2,ink);r(13,8,26,2,shade);r(14,8,15,1,fg)
     if j==3:
      p([(22,39),(41,39),(51,53),(12,53)],ink)
      p([(23,39),(40,39),(47,51),(16,51)],fg)
      for x in range(18,46,6):box(x,49,4,3,1,hi)
      r(22,44,20,2,shade);heart(28,39,white)
      p([(19,2),(27,7),(32,0),(37,7),(45,2),(42,13),(22,13)],ink)
      p([(21,5),(27,9),(32,3),(37,9),(43,5),(41,11),(23,11)],'#ffd052')
      o(30,7,5,5,shade);r(31,8,2,2,hi)
     if j==4:
      r(30,39,2,11,shade)
      for y0 in (40,44,48):r(32,y0,2,2,white)
      for x,y0 in ((25,43),(37,47)):daisy(x,y0,hi)
      p([(10,13),(15,3),(22,0),(35,1),(43,11),(17,11)],ink)
      p([(13,10),(16,4),(22,1),(34,3),(40,10)],fg)
      box(17,8,27,6,2,ink);box(19,9,23,3,1,hi)
      o(7,8,9,9,ink);o(8,9,7,7,white);daisy(25,5,hi)
    # Trim transparent edges, including around the removable collar.
    x0,y0,x1,y1=art.im.getbbox()
    save('wear%d%d%d'%(pet,j,i))
    key='wear%d%d%d'%(pet,j,i)
    A[key]=A[key].crop((x0*2,y0*2,x1*2,y1*2))
    yield key,[x0*2,y0*2]
 for j in range(5):
  new(26,23)
  fg,shade,hi=fabrics[[0,2,3,1,4][j]]
  if j==0:
   for x in (1,14):
    box(x,4,11,15,4,ink);box(x+2,6,7,11,2,fg);r(x+3,7,4,2,hi)
   o(8,6,10,10,ink);o(10,8,6,6,'#ffcf65')
  else:
   p([(0,7),(7,1),(18,1),(25,7),(21,13),(20,13),(20,21),(5,21),(5,13),(4,13)],ink)
   p([(2,7),(8,3),(17,3),(23,7),(21,11),(18,10),(18,19),(7,19),(7,10),(4,11)],fg)
   if j==1:
    for y in (8,13,18):r(7,y,12,2,hi)
   if j==2:
    box(7,3,12,11,2,hi)
    for x in (8,15):r(x,3,3,10,shade);r(x+1,8,1,2,white)
    box(8,10,10,7,2,shade);r(10,12,6,2,fg)
   if j==3:
    p([(6,11),(19,11),(24,21),(1,21)],ink);p([(7,12),(18,12),(21,19),(4,19)],fg)
    r(7,11,12,2,shade);heart(9,5,white)
   if j==4:
    r(12,5,1,14,shade)
    for y in (7,11,15):r(13,y,1,1,white)
    daisy(8,10,hi)
   box(9,1,8,5,2,ink);r(10,1,6,3,hi)
  save('style'+str(j))
def bedding():
 for i,(fg,shade,hi) in enumerate((fabrics[2],fabrics[1])):
  new(98,69)
  for x in (4,85):
   box(x,52,9,16,2,ink);r(x+2,58,5,8,'#a05651')
  box(2,3,94,58,9,ink);box(4,5,90,54,8,'#bd6e59');box(6,6,86,33,7,'#ffcd85')
  box(9,11,80,40,7,ink);box(10,12,78,38,6,'#f7b685');box(11,13,76,33,5,'#fff6d8')
  for x in (0,84):
   box(x+3,6,8,46,2,ink);r(x+5,9,4,41,'#ffa770')
   o(x,0,14,14,ink);o(x+2,2,10,10,'#ed9169');o(x+3,2,8,8,'#ffcf86');r(x+5,4,3,2,'#fff6b8')
  box(1,42,96,21,3,ink);box(3,44,92,17,3,'#da8562');r(4,45,90,3,'#ffda91')
  box(5,34,88,21,6,ink);box(7,36,84,17,5,shade);box(8,37,82,13,4,fg)
  save('bed'+str(i))
  new(92,30)
  box(0,0,92,29,6,ink);box(2,2,88,25,5,shade);box(2,2,88,21,5,fg)
  for x in range(6,86,14):
   if i:heart(x,11,hi)
   else:daisy(x+3,14,hi)
   r(x+4,22,3,1,hi)
  box(0,0,92,9,4,ink);box(1,1,90,6,3,hi);r(6,2,80,2,white)
  for x in range(3,90,6):r(x,5,3,1,fg)
  save('quilt'+str(i))
  # Each bear has its own embroidered face, mended ear, ribbon and belly.
  new(30,34)
  fur,light=('#e99b59','#ffc780') if not i else ('#f2cd96','#fff2c7')
  for x in (2,18):
   o(x,0,10,10,ink);o(x+1,1,8,8,fur);o(x+3,3,4,4,'#ff9880')
   box(x-1,18,12,9,4,ink);box(x,19,10,7,3,fur)
  o(5,15,20,18,ink);o(7,17,16,14,fur);o(10,21,10,10,cream)
  for x in (3,17):
   o(x,25,10,9,ink);o(x+1,26,8,7,light);o(x+3,28,4,4,'#ffa188')
  box(3,3,24,18,8,ink);box(4,4,22,16,7,fur);box(6,5,18,14,6,light)
  for x in (8,19):
   o(x,10,3,4,ink);r(x,10,1,1,white);r(x-1,14,4,2,'#ff8e83')
  o(11,12,8,7,cream);r(13,13,4,2,ink);r(14,15,2,2,ink)
  x,y=(20,2) if i else (14,21)
  for dx in (-5,1):
   box(x+dx,y-2,6,6,2,ink);box(x+dx+1,y-1,4,4,1,fg)
  o(x-1,y,4,3,ink);r(x,y,2,2,hi)
  save('toy'+str(i))
def bathroom():
 new(52,65)
 # A little step, porcelain seat, blue flush handle and matching paper roll.
 dark='#665181';shade='#a7cbe5'
 box(4,5,39,26,4,dark);box(5,6,37,24,3,shade);box(6,7,34,20,2,white)
 box(2,2,43,7,3,dark);box(3,3,41,4,2,white);box(20,0,9,3,1,dark);r(21,1,7,1,'#43cdb6')
 box(7,11,34,33,12,dark);box(9,13,30,30,11,shade);box(11,14,26,28,10,white)
 box(10,38,28,20,5,dark);box(12,40,24,16,4,shade);box(14,42,19,12,3,white)
 box(1,28,46,19,9,dark);box(3,29,42,16,7,shade);box(3,28,42,14,7,white)
 o(2,26,44,13,dark);o(4,27,40,11,white);o(9,29,30,7,shade);o(11,31,26,4,'#67ddeb')
 box(6,55,36,9,3,dark);box(7,56,34,7,2,'#55b6cf');box(7,56,33,4,2,'#abf7f0')
 box(41,14,11,16,2,dark);r(42,15,9,14,white);r(45,24,5,1,shade);o(39,14,7,9,dark);o(40,15,5,7,white);o(41,17,3,4,shade)
 save('toilet')
 new(100,77)
 box(0,0,100,5,2,ink);box(2,1,96,2,1,'#ffd582')
 for j in range(7):
  x=5+j*13
  box(x+3,1,5,8,2,ink);r(x+4,2,3,6,'#ffe294')
  box(x,6,14,70,3,'#596298');box(x+1,7,12,68,2,'#62b9da');box(x+2,7,9,66,2,'#aff6f1')
  r(x+3,9,3,61,'#ddfff1');r(x+1,65,12,3,'#68c2dd')
  for y in range(15,61,19):daisy(x+7,y+(j%2)*6,white)
 # crescent hanging sign
 box(32,23,36,30,5,dark);box(33,24,34,27,5,'#ffb369');box(35,25,30,23,4,'#ffe89f')
 o(41,28,16,17,'#905d9b');o(47,27,14,14,'#ffe89f');daisy(56,35,'#de684c')
 save('curtain')
 new(54,34)
 box(19,0,15,25,5,ink);box(21,2,11,20,4,shade);box(22,3,9,17,4,white)
 box(23,9,7,5,2,ink);r(24,10,5,2,'#4499ba')
 for x in (4,39):
  box(x,9,11,9,3,ink);box(x+1,10,9,7,2,'#ff9292' if x==4 else '#74d5ff')
 box(0,15,54,18,8,ink);box(2,17,50,14,6,shade);box(3,17,48,11,5,white)
 o(4,14,46,9,ink);o(6,15,42,7,white);o(9,16,36,5,'#62bfe0');r(25,13,4,6,'#abebff')
 save('sink')
 new(9,9);o(0,0,9,9,'#409abb');o(1,1,7,7,'#98ebff');o(2,2,3,3,white);save('bubble')
def pictures():
 # Door, crescent, small sandwich, living room sofa.
 new(22,22)
 box(3,0,16,21,2,ink);box(4,1,14,19,1,'#ce7057');r(5,2,11,17,'#ffad6e')
 box(6,3,9,8,1,ink);box(7,4,7,6,1,'#9eeaff');r(10,4,1,6,white);r(7,7,7,1,white)
 box(6,13,6,5,1,'#ef8755');o(13,11,4,4,ink);r(14,12,2,2,'#ffe86c')
 box(1,19,20,3,1,ink);r(2,20,18,1,'#ffda88');save('door')
 new(20,20)
 o(0,2,17,17,ink);o(2,3,14,14,'#ffcf53')
 o(7,0,13,13,ink);o(9,-1,12,12,(0,0,0,0));daisy(14,5,'#ffcf53');save('moon')
 new(32,27)
 box(2,9,28,16,6,ink);box(4,11,24,12,4,'#f3984d');box(2,12,28,9,4,ink);box(3,13,26,7,3,'#e95745')
 for x in (1,7,14,21):o(x,10,10,8,ink);o(x+1,11,8,6,'#8dcc49')
 p([(4,13),(23,13),(16,19)],'#ffda5e')
 box(1,2,30,13,6,ink);box(2,3,28,11,5,'#f09549');box(3,3,25,9,5,'#ffd678')
 for x,y in ((8,7),(14,5),(21,8),(13,9)):r(x,y,3,1,white)
 save('sandwich')
 new(44,32)
 for x in (5,34):box(x,25,5,6,1,ink)
 box(4,1,36,24,5,ink);box(5,2,34,21,4,'#e38572')
 for x in (6,22):box(x,3,15,13,3,'#ffb39e');r(x+7,9,2,2,'#dc716b')
 box(4,16,36,12,3,ink);box(5,17,34,9,2,'#f77882');r(7,18,30,3,'#ffbca5')
 for x in (0,35):
  box(x,12,9,15,4,ink);box(x+1,13,7,13,3,'#fd8e85');r(x+2,14,4,3,'#ffccaf')
 box(25,8,9,10,2,ink);box(26,9,7,8,2,'#68dad4');r(28,12,3,2,white)
 save('sofa')
 new(32,32)
 box(1,4,30,27,3,ink);box(2,5,28,24,2,'#d17055');box(3,6,26,19,2,'#ffe3a2')
 for x in (4,16):
  box(x,7,12,17,2,ink);box(x+1,8,10,15,1,'#fc9e72')
  r(x+2,9,8,2,'#ffcf8a');o(x+(7 if x==4 else 2),15,3,3,ink)
 box(0,1,32,6,2,ink);box(1,2,30,4,2,'#ffc079');r(3,2,26,2,'#fff37d')
 save('wardrobe')
 new(38,42)
 box(0,0,38,42,6,ink);box(1,1,36,39,5,'#ffcc75');box(3,3,32,35,4,ink);box(4,4,30,33,3,'#a8e8fd')
 p([(4,27),(4,20),(20,4),(27,4)],'#d9ffff');p([(7,31),(6,29),(31,4),(33,7)],'#d9ffff')
 save('mirror')
 # A small house with twin lit windows, roof tiles and its own flowers.
 new(62,52)
 r(43,3,8,19,ink);r(44,4,6,12,'#ba6e65')
 box(6,21,50,28,2,ink);r(8,21,46,26,'#ffdf9c');r(8,24,46,3,'#ffa77e')
 for s,c in ((0,ink),(2,'#dd4f72'),(4,'#ff91a0')):
  p([(s,21+s//2),(29,0+s),(33,0+s),(61-s,21+s//2),(61-s,25-s//2),(s,25-s//2)],c)
 for y in (10,15,20):
  for x in range(37-y,25+y,8):r(x,y,5,1,'#ec607a')
 for x in (11,40):
  box(x,29,11,11,2,ink);r(x+1,30,9,9,'#85dbec');r(x+5,30,1,9,white);r(x+1,34,9,1,white)
 box(24,28,14,21,5,ink);box(26,30,10,18,4,'#e77b72');r(33,39,2,2,'#ffe375')
 heart(27,13,white)
 for x in (1,10,42,50):
  o(x,40,11,11,ink);o(x+1,41,9,9,'#79d880');daisy(x+5,45,'#fffdcb')
 save('cottage')
def care_art():
 palettes()
 origin=dict(wardrobe())
 bedding();bathroom();pictures()
 for key,palette in zip(['Coral','Sky','Mint','Cream','Lilac','Peach'],[
  ('#ffc4cd','#de78a4','#fff0e8'),('#abe7ff','#5bb6d7','#ebfcff'),('#b0f2c5','#5abe97','#e9ffdd'),
  ('#fff6d8','#dfab78','#fffefa'),('#e3ceff','#9881ce','#f6eafa'),('#ffdc94','#eb975f','#fff8ca')]):
  raised(74,50,'room'+key,*palette)
 raised(86,87,'tileHouse','#ffeab7','#efaa6a','#fffde4')
 return origin

def bath_art():
 # Small layered sprites, so both siblings can use the original bathroom.
 blue,ice,water='#505583','#c6ecff','#51c9e6'
 new(156,36)
 for x in (20,125):
  box(x,25,11,11,3,ink);box(x+2,26,7,8,2,'#ee965e');r(x+3,31,5,2,'#ffde8a')
 box(5,2,146,30,15,blue);box(7,3,142,27,13,'#9cc9e6')
 box(8,3,139,23,11,'#d7efff');box(11,4,132,18,8,white)
 box(0,0,156,10,5,blue);box(2,2,152,6,3,ice);r(5,2,146,3,white)
 for x in (23,45,104,126):daisy(x,16,'#7acddd')
 # A striped, folded hand towel over the rim.
 box(57,1,42,26,3,ink);box(59,2,38,23,2,'#f77c90');box(59,2,35,20,2,'#ffa8a4')
 r(61,3,30,2,'#ffe2ca');r(59,19,38,2,white);r(60,22,36,1,'#ffd174')
 heart(70,5,'#c64773',2);heart(71,6,white,2)
 save('bathFront')
 new(148,18)
 box(1,2,146,16,8,blue);box(3,3,142,15,7,white)
 box(6,5,136,13,6,'#469bd3');box(8,6,132,12,5,'#85eff9')
 for x in (14,22,33,96,116,124):r(x,9+x%5,6,1,white)
 save('bathWater')
 # Facing the bather, with a bright bill and a little curled wing.
 new(32,27)
 o(4,0,18,18,ink);o(6,2,14,14,'#ffcb32');o(7,2,12,11,'#ffe768')
 box(0,8,11,6,3,ink);box(1,9,9,4,2,'#ff8b38')
 box(10,5,4,5,2,ink);r(11,6,1,2,white);r(14,10,4,2,'#ff9860');r(9,3,5,1,white)
 p([(6,13),(22,13),(30,10),(31,16),(28,23),(24,26),(9,26),(4,22),(3,17)],ink)
 p([(8,12),(21,15),(29,13),(29,17),(25,23),(22,24),(9,24),(5,21),(5,17)],'#ffbf32')
 o(6,12,20,11,'#ffe768');box(13,15,13,7,3,'#ec923e');box(14,15,11,5,2,'#ffcb32')
 r(16,16,6,1,'#fff797');r(8,16,2,4,white)
 save('rubberDuck')
 new(36,20)
 for x,y,w in [(0,9,11),(5,4,13),(14,0,14),(22,6,14),(9,8,12),(18,9,11)]:
  o(x,y,w,w,'#71bfd8')
 for x,y,w in [(0,9,11),(5,4,13),(14,0,14),(22,6,14),(9,8,12),(18,9,11)]:
  o(x+1,y+1,w-2,w-2,ice);o(x+1,y+1,w-3,w-4,white)
 save('suds')
 new(26,22)
 box(1,5,24,16,6,ink);box(3,7,20,12,4,'#ed658a')
 box(3,6,20,10,4,'#ffacc4');r(6,8,11,2,white);heart(10,9,'#d3477c')
 for x in (0,15,20):
  y=0 if x==15 else 3
  o(x,y,6,6,blue);o(x+1,y+1,4,4,ice);r(x+2,y+1,2,2,white)
 save('bathSoap')
 new(36,32)
 for width,c in ((8,ink),(5,'#70c8d6'),(2,'#dcfcff')):
  art.d.line([(4,27),(20,10)],c,width)
 o(13,1,17,17,ink);o(15,3,13,13,'#86b4e6');o(18,3,8,8,ice)
 p([(14,15),(28,3),(35,11),(21,23)],ink)
 p([(17,15),(28,6),(32,11),(21,20)],'#d9faff')
 for x,y in [(21,16),(24,13),(27,11)]:r(x,y,3,3,blue)
 save('sprayer')
 new(8,11)
 for n,c in [(0,'#2d87bf'),(1,water)]:
  p([(3,0+n),(7-n,6),(0+n,6)],c);o(n,3+n,8-2*n,8-2*n,c)
 r(2,5,2,3,white)
 save('drop')
 new(26,24)
 box(2,0,23,22,3,ink);box(4,2,19,18,2,'#b67ac1')
 box(0,0,21,24,3,ink);box(2,2,17,20,2,'#f78098');r(3,2,15,14,'#ffa7ac')
 r(2,17,17,2,cream);r(3,20,15,1,'#ffcc6d');heart(7,6,white)
 save('towel')
 new(56,24)
 # Rose terrycloth wrap with a scalloped collar and peeking paws.
 box(3,0,50,24,7,ink);box(5,1,46,21,6,'#e06182');box(6,1,44,18,5,'#ffa7ac')
 for mirror in (False,True):
  def flap(pts,c):p([(55-x if mirror else x,y) for x,y in pts],c)
  flap([(5,4),(12,0),(44,0),(24,14)],ink)
  flap([(7,4),(13,1),(40,1),(24,12)],'#ffe1c1')
  flap([(7,4),(13,2),(34,2),(24,10)],'#ffbdbc')
  x=1 if mirror else 45
  o(x,5,10,11,ink);o(x+1,6,8,8,cream)
 r(7,18,42,2,cream);heart(24,9,'#d74269');r(25,10,2,1,white)
 save('bathWrap')
