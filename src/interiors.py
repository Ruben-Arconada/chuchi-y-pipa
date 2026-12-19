"""Four rooms of the siblings' house, drawn on the same grid as the garden."""
from PIL import Image, ImageDraw

MILK = '#fffbea'
CORN = '#ffdb71'
PEACH = '#ff9485'
MINT = '#89dcc2'
WOOD = '#ad6764'
BLUE = '#5983a4'


class Room:
    def __init__(self, base):
        self.image = Image.new('RGBA', (240, 136), base)
        self.d = ImageDraw.Draw(self.image)

    def r(self, x, y, w, h, color):
        self.d.rectangle((x, y, x+w-1, y+h-1), color)

    def oval(self, x, y, w, h, color):
        self.d.ellipse((x, y, x+w-1, y+h-1), color)

    def box(self, x, y, w, h, radius, color):
        self.d.rounded_rectangle((x, y, x+w-1, y+h-1), radius, color)

    def panel(self, x, y, w, h, edge, main, light, radius=2):
        self.box(x, y, w, h, radius, edge)
        self.box(x+1, y+1, w-2, h-2, max(0, radius-1), main)
        self.r(x+radius, y+1, w-2*radius, 1, light)

    def glint(self, x, y, color):
        self.r(x-1, y, 3, 1, color)
        self.r(x, y-2, 1, 5, color)

    def flower(self, x, y, color):
        self.oval(x-2, y-2, 5, 5, color)
        self.r(x, y, 1, 1, CORN)

    def plant(self, x, y, color, bloom=False):
        for dx, dy, size in [(-7,-12,6),(4,-14,5),(-1,-18,7),(-7,-7,4),(2,-9,4)]:
            self.d.line([(x,y-5),(x+dx,y+dy)], '#4a9774')
            self.oval(x+dx-size//2, y+dy-size//2, size+1, size, '#489572')
            self.oval(x+dx-size//2, y+dy-size//2, size, size-2, '#8fc865')
            self.r(x+dx-1, y+dy-1, 2, 1, '#d0eb8c')
        if bloom:
            for a,b in [(-6,-15),(0,-19),(6,-13)]:
                self.flower(x+a,y+b,'#ff7780')
        self.box(x-5,y-7,11,8,2,WOOD)
        self.r(x-4,y-6,9,6,color)
        self.r(x-3,y-5,1,3,MILK)
        self.panel(x-6,y-8,13,4,WOOD,color,MILK,1)

    def floor(self, night=False):
        edge, wall, board, shine, grain = (
            ('#735d8e','#9982bf','#ac8cc1','#c4a4d8','#9c7eb2') if night else
            ('#d99077','#ffdbc0','#ffcb92','#ffebbb','#f6b47c'))
        self.r(0,65,240,71,edge)
        self.r(0,66,240,6,wall)
        self.r(0,66,240,1,shine)
        for y in range(73,136,9):
            self.r(0,y,240,8,board)
            self.r(0,y,240,1,shine)
            for x in range(y*3 % 62-62,240,62):
                self.r(x,y,1,8,edge)
                self.r(x+8,y+5,16,1,grain)
                self.r(x+30,y+3,4,1,grain)

    def rug(self, x, y, w, h, colors):
        for i,col in enumerate(colors):
            self.oval(x+i*3, y+i, w-i*6, h-2*i, col)
        for a in range(x+20,x+w-16,15):
            self.glint(a,y+h//2,colors[2])

    def window(self, night=False, cafe=False):
        edge = '#625384' if night else '#c57c70'
        frame = '#abc0f9' if night else '#fff8d5'
        shadow = '#957bbd' if night else '#ffcf96'
        self.panel(90,10,60,48,edge,frame,MILK,5)
        self.box(93,13,54,42,3,edge)
        sky = (['#48509b','#555fac','#676ccc','#7d83de','#a394df']
               if night else ['#6cc7ef','#88d8ff','#a2e8fd','#bff5fc','#e3ffff'])
        for i,c in enumerate(sky):
            self.r(94,14+8*i,52,8,c)
        if night:
            self.oval(110,24,17,17,'#ffe177')
            self.oval(112,25,14,14,'#fff3a3')
            self.oval(116,22,14,14,sky[2])
            self.r(116,22,14,8,sky[1])
            for a,b in [(104,29),(137,27),(131,39)]:
                self.glint(a,b,'#fff4bf')
            for x,y in [(114,22),(130,32),(141,34),(109,40),(102,35),(133,24),(120,44)]:
                self.r(x,y,1,1,MILK)
            for x,y,w in [(94,41,12),(101,44,12),(109,48,13),(120,50,12),(132,47,10),(136,43,9)]:
                self.oval(x,y,w,8,'#bab2f8')
                self.r(x,y+3,w,54-y-3,'#bab2f8')
            self.r(94,51,52,3,'#c7c4ff')
        else:
            for x,y in [(103,30),(124,25)]:
                self.oval(x,y,7,5,MILK)
                self.oval(x+4,y-3,10,8,MILK)
                self.oval(x+12,y+1,8,4,MILK)
                self.r(x+2,y+3,16,2,MILK)
            for x,y,w in [(94,39,26),(111,42,20),(123,35,23)]:
                self.oval(x,y,w,16,'#69c39e')
                self.oval(x,y+2,w,14,'#9ddd79')
            self.r(94,46,52,8,'#b4e979')
            for x in range(96,146,7):
                self.box(x,45,3,8,1,'#ffdfa1')
            self.r(94,48,52,2,'#fff2c2')
            self.r(119,14,2,40,frame)
            self.r(94,37,52,2,frame)
        self.panel(87,54,66,5,edge,shadow,frame)
        main, dark, hi = (('#9983d8','#7264af','#cbb0ff') if night else
                          ('#ff9b8e','#d7757b','#ffd2b8'))
        for flip in (False,True):
            def turn(x):
                return 239-x if flip else x
            def curtain(points,col):
                self.d.polygon([(turn(a),b) for a,b in points],col)
            curtain([(85,12),(109,12),(102,28),(96,40),(101,58),(85,58)],dark)
            curtain([(86,13),(107,13),(100,28),(94,40),(99,56),(86,56)],main)
            curtain([(90,13),(98,13),(92,39),(94,56),(90,56)],hi)
            curtain([(98,13),(101,13),(92,40)],dark)
            for k in (0,1):
                self.r(turn(90)-6,39+k*2,13,2,[CORN,'#f5b269'][k])
            for a,b in [(88,30),(96,25),(94,34),(89,49),(94,54)]:
                self.r(turn(a),b,1,1,frame)
        if cafe:
            for i in range(10):
                x = 85+i*7
                col = MILK if i%2 else PEACH
                self.box(x,9,7,19,3,edge)
                self.box(x,9,7,17,3,col)
                self.r(x,10,7,12,col)

    def export(self):
        return self.image.resize((480,272),Image.Resampling.NEAREST)


def living_room():
    a = Room('#ffedc5')
    for x in range(0,240,12):
        a.r(x,0,6,67,'#ffe4be')
        for y in range(4,64,16):
            a.flower(x+2,y+(8 if x%24 else 0),'#fff4d4')
    a.floor()
    a.window()
    a.rug(18,79,204,34,['#cf8d70','#53b9b6','#abebe0','#fff0b0','#78d2c4'])
    # Little sofa with a plump cushion at each end.
    a.oval(66,72,108,10,'#da9a79')
    for x in (74,160):
        a.box(x,70,6,10,2,WOOD)
    a.panel(69,50,102,25,'#b76268','#ee7b7c','#ffa69a',7)
    for x in (73,105,137):
        a.panel(x,52,31,16,'#d96471','#ff9c8b','#ffc0a5',4)
        a.r(x+14,58,2,2,'#e47978')
    a.panel(68,65,104,11,'#ba5a6c','#ff8d8a','#ffd4af',4)
    a.r(74,70,92,1,'#eb6e77')
    for x in (64,160):
        a.panel(x,60,16,16,'#b65c71','#f67780','#ffb9a2',5)
    for x,col in [(81,CORN),(143,MINT)]:
        a.panel(x,54,16,13,'#c36e68',col,MILK,3)
        a.flower(x+7,60,MILK)
    # Shelves, books, a pair of cloth storage baskets.
    a.oval(-10,74,46,6,'#da9a79')
    a.panel(-3,24,36,53,WOOD,'#ffc079','#ffeaa4')
    for y in (28,44,60):
        a.r(0,y,30,13,'#bb7461')
        a.r(0,y+1,30,12,'#d6936c')
        a.r(0,y+13,32,1,'#ffe1a3')
    for y in (41,57):
        for i,col in enumerate(('#82d7cb',CORN,'#f5837b','#a991d8',MINT,MILK,'#ff9c56')):
            h = 9+((i*5+y)%4)
            x = i*4+1
            a.r(x,y-h,3,h,col)
            a.r(x,y-h+2,3,1,MILK)
            a.r(x+1,y-2,1,1,'#bb7970')
    for x in (0,15):
        a.panel(x,63,14,10,WOOD,'#f8b96d','#ffeea5')
        a.r(x+5,66,4,2,WOOD)
    a.panel(-4,22,39,5,WOOD,'#f6ad70','#fff3bd')
    a.plant(21,22,MINT,True)
    # Reading lamp, round clock and flower pot.
    a.oval(199,73,27,5,'#da9a79')
    a.r(210,34,4,41,WOOD)
    a.r(211,34,1,41,'#ffe2a1')
    a.box(204,73,16,3,1,WOOD)
    a.d.polygon([(205,24),(218,24),(225,42),(198,42)],WOOD)
    a.d.polygon([(206,25),(217,25),(223,41),(200,41)],CORN)
    a.d.polygon([(208,25),(211,25),(209,41),(204,41)],'#fff0ab')
    a.r(200,40,24,1,MILK)
    a.r(220,43,1,5,WOOD)
    a.oval(219,47,3,3,PEACH)
    a.oval(218,84,26,5,'#da9a79')
    for x,y in [(224,64),(235,59),(231,50),(225,55),(241,62)]:
        a.d.line([(231,79),(x,y)],'#488772',2)
        a.oval(x-6,y-5,12,10,'#62b97c')
        a.oval(x-5,y-5,9,7,'#96d665')
        a.r(x-2,y-2,3,1,'#d2ee91')
    a.panel(221,71,20,16,WOOD,PEACH,'#fff8cd',4)
    a.panel(219,69,24,6,WOOD,'#ffb672','#ffe6ab')
    a.flower(231,80,MILK)
    a.oval(161,20,17,17,WOOD)
    a.oval(162,21,15,15,CORN)
    a.oval(163,22,13,13,MILK)
    a.r(169,23,1,6,WOOD)
    a.d.line([(169,28),(173,30)],WOOD,2)
    a.r(168,27,3,3,PEACH)
    return a.export()

def kitchen():
    a = Room('#aaddce')
    for x in range(0,240,10):
        for y in range(0,66,10):
            a.r(x,y,9,9,'#def4db' if (x+y)%20 else '#cdf0db')
    a.floor()
    for y in range(0,8):
        for x in range(-1,15):
            col = '#ffdfa8' if (x+y)%2 else '#fff1c8'
            a.r(x*16,73+y*8,16,8,col)
    a.window(cafe=True)
    for x in (3,153):
        a.panel(x,6,54,33,WOOD,'#ffb672','#ffeab7',3)
        for u in (x+2,x+28):
            a.panel(u,8,24,29,'#ca8258','#ffdb95',MILK)
            a.panel(u+3,11,18,19,'#cd9458','#9cd1d5','#e7fff5')
            a.r(u+4,20,16,1,'#ffedbc')
            for n in range(2):
                k = u+6+7*n
                a.box(k,14,5,6,1,MILK)
                a.r(k,13,5,2,[PEACH,MINT][n])
                a.box(k,23,5,6,2,[CORN,MILK][n])
            a.r(u+10,32,4,2,WOOD)
    a.panel(-3,56,218,21,'#488c86','#78cbbb','#d2ffd9')
    for x in range(0,210,29):
        a.panel(x,57,28,17,'#508980','#94dac3','#d8ffd9')
        a.r(x+11,60,7,2,'#439186')
        a.r(x+11,60,7,1,MILK)
    a.panel(-2,52,219,6,WOOD,'#ffbf74','#fff7cd')
    # Stove, kettle, tiny herbs on the windowsill.
    a.panel(-1,54,33,25,'#577e82',MILK,'#d7f0e2')
    a.panel(3,62,25,14,'#5a8086','#89b0be','#ccf0fc')
    a.r(6,63,18,2,MILK)
    a.d.line([(7,73),(13,67)],'#c4e3e1',2)
    a.d.line([(13,73),(19,67)],'#c4e3e1')
    for x in range(4,27,6):
        a.oval(x,56,4,4,WOOD)
        a.r(x+1,56,2,2,PEACH)
    a.r(5,52,22,2,WOOD)
    a.oval(5,42,10,9,WOOD)
    a.oval(7,44,6,5,'#cdf0db')
    a.d.polygon([(21,46),(28,43),(28,45),(23,51)],'#e56857')
    a.panel(10,42,15,11,'#aa5855','#ff8877','#ffd5bf',3)
    a.r(13,40,9,3,'#da5852')
    a.r(16,38,3,2,WOOD)
    a.r(12,46,2,4,MILK)
    a.plant(78,51,PEACH)
    a.plant(157,51,CORN,True)
    # A fruit bowl on the island.
    a.oval(84,79,72,5,'#edb282')
    a.panel(86,61,68,21,WOOD,'#efaf75','#ffddaa')
    for x in (90,121):
        a.panel(x,64,29,15,'#cb7457','#ffcf85','#ffeab9')
        a.r(x+11,67,7,2,WOOD)
    a.panel(82,58,76,6,WOOD,'#ffe8b7',MILK)
    for x,y,col in [(111,51,'#86cd65'),(126,50,'#ffa33b'),(119,48,'#ef6354'),(116,52,CORN)]:
        a.oval(x-4,y-4,9,8,col)
        a.r(x,y-5,1,3,WOOD)
        a.r(x+1,y-5,3,1,'#68a24d')
        a.r(x-2,y-2,2,1,MILK)
    a.d.polygon([(106,51),(133,51),(128,58),(111,58)],BLUE)
    a.d.polygon([(108,52),(131,52),(127,57),(112,57)],'#7bd6d6')
    a.r(107,52,25,1,'#d4fff8')
    a.r(112,54,4,1,MILK)
    # Refrigerator decorated with souvenir magnets and a drawing.
    a.oval(204,78,40,7,'#edb282')
    a.panel(205,16,39,65,'#527c8d','#87d5cc','#b2f6d5',6)
    for y,h in [(18,25),(43,35)]:
        a.panel(206,y,34,h,'#539d9b','#aff1dd','#ecfff3',4)
        a.panel(209,y+6,4,12,BLUE,'#fff6bb',MILK,1)
    a.oval(220,28,6,6,'#eb797c')
    a.r(222,27,4,2,'#519465')
    a.flower(232,35,'#f9757c')
    a.r(218,50,16,18,'#65b4ac')
    a.r(217,49,16,18,MILK)
    a.r(219,61,12,3,'#99d772')
    a.r(222,57,6,5,'#ffbc59')
    a.d.polygon([(220,57),(224,53),(229,57)],'#ed8469')
    a.oval(228,51,4,4,CORN)
    a.oval(222,47,5,5,'#fb7467')
    return a.export()


def bedroom():
    a = Room('#9796d6')
    for x in range(0,240,8):
        a.r(x,0,4,68,'#9f9eda')
    for x in range(5,240,19):
        for y in (16,33,50,67):
            a.glint(x,y+x%8,'#ccc0ee')
    a.floor(True)
    a.rug(14,79,212,34,['#7b638f','#be7fa3','#f9d1c5','#ffc17e','#da90ad'])
    a.window(True)
    # Curved fairy lights and little hanging stars.
    for side in range(2):
        def mx(x):
            return 239-x if side else x
        for x in range(85):
            y = int(35 - (x-42)**2/88)
            a.r(mx(x),y,1,1,'#675887')
            if x%12==6:
                a.r(mx(x),y+1,1,3,'#675887')
                a.oval(mx(x)-3,y+3,7,7,'#d6a5bd')
                a.oval(mx(x)-2,y+3,5,6,'#ffcc7b')
                a.oval(mx(x)-1,y+4,3,3,'#fff4bf')
        x=mx(12)
        a.r(x,27,1,21,'#6e6199')
        a.d.polygon([(x,43),(x+2,48),(x+7,49),(x+3,52),(x+4,57),
                     (x,54),(x-4,57),(x-3,52),(x-7,49),(x-2,48)],'#eb936f')
        a.d.polygon([(x,43),(x+2,47),(x+7,48),(x+3,51),(x+4,56),
                     (x,53),(x-4,56),(x-3,51),(x-7,48),(x-2,47)],CORN)
        a.glint(x-1,49,'#fff5b4')
    # A tiny night light between the two beds.
    a.oval(103,83,34,6,'#85608f')
    a.panel(108,72,24,14,'#735078','#d89082','#ffbe95')
    a.panel(109,74,22,9,'#ac6571','#ffbc8f','#ffd69c')
    a.r(118,77,4,2,'#aa5773')
    a.panel(106,70,28,5,'#835375','#ffbf83','#fff6ae')
    a.oval(112,67,16,4,'#976175')
    a.oval(113,67,14,3,'#ffb26a')
    a.r(118,59,4,10,'#e88d60')
    a.r(119,59,2,9,'#ffe288')
    a.d.polygon([(114,52),(125,52),(131,65),(108,65)],'#b86979')
    a.d.polygon([(115,53),(124,53),(129,64),(110,64)],'#ffb567')
    a.d.polygon([(116,53),(123,53),(126,63),(113,63)],'#ffe280')
    a.r(110,63,20,1,'#fff6b8')
    a.glint(119,58,MILK)
    return a.export()

def bathroom():
    a = Room('#86c7d2')
    for x in range(0,240,12):
        for y in range(0,72,12):
            a.r(x,y,11,11,'#ccf2eb' if (x+y)%24 else '#b5e5e3')
            a.r(x,y,11,1,'#e1fff6')
    a.r(0,70,240,4,'#67acbd')
    for y in range(9):
        for x in range(16):
            a.r(x*16,74+y*8,15,7,'#afebe6' if (x+y)%2 else '#a0dada')
    a.rug(57,85,126,24,['#70b3c9','#f38c9a','#ffe2d6','#f59da2','#ffb8ad'])
    # Basin with a tall, round mirror.
    a.oval(12,9,47,45,'#78bac5')
    a.oval(12,7,47,45,BLUE)
    a.oval(13,8,45,43,'#ffb96d')
    a.oval(15,10,41,39,MILK)
    a.oval(16,11,39,37,'#99d6f1')
    a.oval(18,13,35,34,'#bde6f8')
    for x,y,n in [(20,33,16),(23,39,24),(36,37,11)]:
        a.d.line([(x,y),(x+n,y-n)],'#e5fbff',3)
    a.glint(45,28,MILK)
    a.oval(0,84,71,7,'#75bfca')
    a.panel(8,61,55,26,BLUE,'#65beb6','#adebdc')
    for x in (10,36):
        a.panel(x,64,25,20,'#53a4ab','#8de2cc','#c5f8dc')
        a.r(x+10,68,6,2,BLUE)
    a.oval(8,50,54,18,BLUE)
    a.oval(9,51,52,16,'#c7e5ef')
    a.panel(4,56,62,7,BLUE,MILK,'#ffffff')
    a.oval(12,56,46,5,'#b4d7e3')
    a.panel(32,47,5,12,BLUE,'#dbedfb',MILK)
    a.panel(32,46,11,5,BLUE,'#dbedfb',MILK)
    a.r(39,49,4,3,BLUE)
    a.r(40,49,2,2,MILK)
    for x,col in [(24,PEACH),(43,BLUE)]:
        a.panel(x,54,4,5,BLUE,col,MILK,1)
    a.panel(7,46,9,11,BLUE,PEACH,MILK)
    a.r(10,43,3,4,BLUE)
    a.r(10,43,7,1,BLUE)
    a.flower(11,51,MILK)
    for x,col in [(53,PEACH),(57,CORN)]:
        a.r(x,41,2,13,col)
        a.r(x+1,41,3,5,MILK)
    a.panel(51,48,10,9,BLUE,'#c69eee','#f7dcea')
    a.panel(66,33,19,4,BLUE,'#b1e6f1',MILK,1)
    a.panel(69,32,13,22,BLUE,'#ffc269',MILK)
    a.r(70,49,11,2,MILK)
    a.flower(75,41,MILK)
    # A shelf of folded towels and a warm bath full of foam.
    a.panel(166,38,61,5,BLUE,MILK,'#ffffff')
    for y,c in [(33,PEACH),(28,CORN),(23,MINT)]:
        a.panel(169,y,24,6,BLUE,c,MILK)
        a.r(187,y+1,2,4,MILK)
    a.plant(213,37,'#ffb56f')
    a.oval(163,84,85,8,'#75bfca')
    for x in (176,224):
        a.panel(x,80,7,9,BLUE,'#efbf7d',MILK)
    a.panel(164,55,77,30,BLUE,'#b6d5e9',MILK,12)
    a.box(166,58,72,23,9,'#def4fb')
    a.box(168,59,68,19,8,MILK)
    a.panel(228,47,5,11,BLUE,'#d7e6ed',MILK)
    a.panel(221,45,12,5,BLUE,'#d7e6ed',MILK)
    a.r(221,47,4,5,BLUE)
    a.r(222,47,2,4,'#d7e6ed')
    for x,y,w in [(164,51,11),(171,45,14),(181,50,10),(190,52,10),(194,48,10),(199,46,14),
                  (210,51,10),(219,54,8),(202,42,5),(173,40,4),(160,44,4),(222,29,6)]:
        a.oval(x,y,w,w,'#6bbad2')
        a.oval(x+1,y+1,w-2,w-2,'#d3f8ff')
        a.oval(x+1,y+1,w-3,w-3,'#ffffff')
    a.panel(158,57,84,7,BLUE,'#d1e7f2',MILK,3)
    a.r(161,59,77,2,MILK)
    a.panel(184,58,20,19,BLUE,PEACH,'#ffc6ba')
    a.r(185,71,18,2,MILK)
    a.flower(194,65,MILK)
    return a.export()


def interiors():
    return {'salon':living_room(), 'cocina':kitchen(),
            'dormitorio':bedroom(), 'bano':bathroom()}
