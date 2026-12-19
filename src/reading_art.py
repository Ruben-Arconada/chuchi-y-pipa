"""Small word-picture illustrations for the reading activity."""
from math import cos, sin, tau
from PIL import Image, ImageDraw


def reading_art():
    art = {}
    ink, milk, white = '#492f46', '#fff4d8', '#fffef9'
    yellow, gold, orange, toast = '#ffe461', '#ffb338', '#fb873f', '#b35741'
    rose, coral, red = '#ff99b0', '#ff6578', '#c43d5a'
    sky, aqua, sea = '#a4edff', '#50ccea', '#3876a5'
    mint, leaf, pine = '#c9f96e', '#81d455', '#328155'
    lilac, iris = '#c7abff', '#9977d6'

    def save(name):
        art[name] = image.resize((112, 92), Image.Resampling.NEAREST)
        image.paste((0, 0, 0, 0), (0, 0, 56, 46))

    image = Image.new('RGBA', (56, 46))
    pen = ImageDraw.Draw(image)

    def oval(color, x, y, w, h, edge=None, size=2):
        pen.ellipse((x, y, x+w-1, y+h-1), color, edge, size)

    def rect(color, x, y, w, h, radius=0, edge=None, size=2):
        pen.rounded_rectangle((x, y, x+w-1, y+h-1), radius, color, edge, size)

    def poly(color, points, edge=None, size=2):
        pen.polygon(points, color, edge, size)

    def line(color, points, width=1):
        pen.line(points, color, width, joint='curve')

    def eye(x, y, w=5, h=7):
        rect(ink, x, y, w, h, w//2)
        shine = 2 if w>=6 else 1
        rect(white, x+1, y+1, shine, shine)
        rect('#995776', x+1, y+h-2, w-3, 1)

    # Sun with twelve amber rays.
    rays = []
    for i in range(24):
        r = 22 if i%2 == 0 else 15
        rays.append((round(27.5+r*cos(i*tau/24)), round(22.5+r*sin(i*tau/24))))
    poly(gold, rays, ink, 1)
    oval(orange, 13, 8, 30, 30, ink)
    oval(yellow, 15, 10, 26, 23)
    line(milk, [(19,17),(22,14),(26,13)], 2)
    for x in (19, 32):
        eye(x, 18, 5, 6)
    for x in (17, 33):
        oval('#ff9171', x, 24, 6, 3)
    line(ink, [(25,25),(27,27),(28,27),(30,25)], 2)
    save('sol')

    # A plump oval loaf with three slashes in the crust.
    poly(toast, [(2,25),(5,18),(11,12),(21,8),(33,8),(44,12),(51,18),
                 (54,25),(52,33),(46,37),(34,39),(19,39),(9,37),(4,33)], ink)
    oval('#e89342', 5, 11, 46, 24)
    oval('#ffc864', 7, 10, 42, 21)
    for x,y in [(15,15),(26,12),(37,14)]:
        poly('#db703a', [(x-3,y+1),(x,y-1),(x+4,y+2),(x+6,y+6),
                         (x+5,y+10),(x+2,y+7),(x-2,y+5)])
        poly('#ffe89f', [(x-3,y+1),(x,y),(x+3,y+4),(x+4,y+7),(x,y+5)])
    for x,y in [(12,19),(10,22),(23,24),(36,25),(16,28),(45,23),(24,15),(39,30)]:
        rect(milk, x,y,2,1)
    save('pan')

    # Fish, fins and forked tail.
    poly(orange, [(36,22),(50,10),(53,10),(52,18),(49,24),(53,35),(49,36),(36,28)], ink)
    line(yellow, [(44,23),(49,17)], 2)
    line(gold, [(44,26),(49,31)], 2)
    poly(coral, [(14,14),(20,6),(26,4),(32,5),(30,9),(35,15)], ink)
    poly(coral, [(18,33),(30,41),(30,35),(36,32)], ink)
    oval('#f36c4c', 2,10,42,27,ink)
    oval('#ffad45', 4,12,36,21)
    oval('#ffdc78', 7,13,24,8)
    poly(milk, [(20,12),(25,12),(29,18),(30,24),(28,31),(25,34),(20,34),(24,27),(24,19)])
    poly(coral, [(22,24),(29,22),(33,24),(30,29),(24,30)], toast,1)
    eye(11,17,6,8)
    oval(rose, 14,25,6,3)
    line(ink, [(5,26),(8,27),(10,25)], 1)
    rect(milk, 13,14,4,1)
    save('pez')

    # Crescent cut directly from a full disc.
    oval(gold, 7,2,42,42,ink)
    oval('#ffeb84', 9,4,38,35)
    oval(ink, 23,-3,36,36)
    oval((0,0,0,0), 25,-5,36,36)
    # Clear the outside of the inner arc above and beyond the horns.
    mask = Image.new('L', image.size)
    ImageDraw.Draw(mask).ellipse((7,2,48,43), 255)
    image.paste((0,0,0,0),(0,0,56,46),mask.point(lambda n:255-n))
    oval('#f2b74c', 13,19,6,6)
    oval('#f2b74c', 19,29,4,4)
    oval('#f2b74c', 25,34,6,4)
    line(white, [(14,15),(17,11),(22,8)], 2)
    save('luna')

    # Cottage with a gable, recessed door, chimney and two windows.
    rect('#cf795e', 35,6,9,16,1,ink)
    rect('#ffb07a', 34,4,11,5,1,ink,1)
    rect('#ec9b63', 8,17,40,26,2,ink)
    rect('#ffe1a3', 10,20,36,18)
    poly('#ffe1a3', [(10,21),(27,9),(45,21)])
    poly('#d44569', [(2,21),(25,2),(30,2),(53,21),(51,25),(46,25),(28,11),(9,25),(4,25)], ink)
    line('#ff95a2', [(6,21),(26,5),(29,5),(48,20)],2)
    rect('#9e5947', 22,26,12,17,3,ink)
    rect('#dc8654', 24,28,5,13,1)
    rect(yellow, 30,34,2,2)
    for x in (12,35):
        rect(aqua, x,25,9,10,1,ink,1)
        rect(sky,x+1,26,6,4)
        rect(milk,x+4,26,1,8)
        rect(milk,x+1,30,7,1)
        rect(toast,x-1,35,11,2,1)
    oval(sky,24,15,8,8,ink,1)
    save('casa')

    # Pipa's striped face.
    for flip in (False, True):
        def ear(c, pts):
            poly(c, [(55-x if flip else x,y) for x,y in pts])
        ear(ink, [(5,23),(7,6),(9,2),(13,2),(24,12)])
        ear(lilac, [(7,23),(9,7),(10,4),(12,4),(22,14)])
        ear(rose, [(10,18),(11,7),(19,14)])
    oval(iris, 3,9,50,34,ink)
    oval(lilac, 5,11,46,28)
    oval('#dfceff', 9,12,36,18)
    oval(lilac, 9,15,37,22)
    for x,y in [(19,12),(26,11),(33,12)]:
        rect(iris,x,y,4,6 if x!=26 else 8,2)
    for x in (5,45):
        rect(iris,x,23,6,2,1)
        rect(iris,x,28,6,2,1)
    for x in (14,35):
        eye(x,21,7,9)
        oval(rose,x-1,30,9,4)
    oval(milk,19,30,18,10)
    poly(ink,[(25,29),(30,29),(28,32),(27,32)])
    line(ink,[(23,33),(25,35),(28,32),(30,35),(32,33)])
    for y in (30,34):
        line(ink,[(1,y+1),(9,y)],2)
        line(ink,[(46,y),(54,y+1)],2)
    save('gato')

    # Duck in profile.
    poly(gold, [(10,29),(12,20),(29,19),(38,24),(46,23),(52,19),(52,26),
                (49,34),(43,40),(35,43),(20,43),(12,39)],ink)
    oval(yellow,10,3,24,24,ink)
    oval(yellow,12,17,18,24)
    oval(yellow,15,24,32,14)
    oval('#fff698', 14,6,15,9)
    poly(orange,[(2,16),(12,15),(16,19),(13,23),(5,23),(2,21)],ink)
    line(toast,[(3,19),(11,19)])
    eye(18,11,5,7)
    oval('#ff9f72',23,18,6,3)
    poly('#ffb33a',[(23,33),(25,28),(29,26),(35,27),(44,27),(40,34),(34,37),(28,37)],toast,1)
    oval('#fff18b',25,27,13,7)
    save('pato')

    # Wooden table in perspective.
    for x,y in [(12,15),(37,15),(6,20),(43,20)]:
        rect('#c2744d',x,y,7,23,1,ink)
        rect('#ffbf72',x+2,y+5,2,15)
    rect(toast,2,14,52,10,2,ink)
    rect('#ef9c5e',4,15,48,5)
    poly('#ffcf89',[(2,16),(12,4),(43,4),(53,16)],ink)
    line('#fff0b1',[(7,14),(14,7),(40,7)],2)
    for x,y in [(21,9),(31,12),(37,9),(13,12)]:
        rect('#e8a060', x,y,5,1)
    save('mesa')

    # Steam, a spoon and a bowl of vegetable soup.
    for x in (13,22,31):
        line('#987b9b',[(x,12),(x+2,9),(x-1,5),(x,2)],2)
    rect(sea,17,37,22,6,2,ink)
    poly(aqua,[(4,21),(51,21),(47,32),(40,39),(15,39),(8,32)],ink)
    poly(sky,[(8,24),(43,24),(36,35),(16,35)],None)
    oval(milk,3,14,49,15,ink)
    oval('#f5a631',6,17,43,9)
    oval('#ffdc6b',9,18,35,6)
    for x,y in [(11,21),(21,19),(32,22),(25,23)]:
        rect('#ea6536',x,y,5,3,1)
        oval(pine,x+5,y-1,3,3)
    line(ink,[(36,22),(50,5)],6)
    oval(ink,47,2,7,7)
    line('#c5d6ef',[(36,22),(50,5)],3)
    rect(white,15,30,4,3,1)
    save('sopa')

    # Open palm with five fingers.
    skin, shadow='#ffc490','#ed8768'
    rect(shadow,19,29,18,16,2,ink)
    rect(shadow,11,17,35,22,9,ink)
    for x,y in [(11,10),(20,4),(29,1),(38,6)]:
        rect(skin,x,y,9,25-y,4,ink)
        rect(milk,x+2,y+3,2,4,1)
    line(ink,[(35,31),(49,19)],10)
    oval(ink,44,14,11,11)
    line(skin,[(35,31),(49,19)],6)
    oval(skin,46,16,7,7)
    rect(skin,13,18,30,18,6)
    rect(skin,15,21,25,11)
    rect(skin,21,32,11,11)
    line(shadow,[(34,33),(35,29),(40,25)],2)
    line(shadow,[(19,24),(24,26),(29,25)])
    image.paste(image.crop((5,0,61,46)),(0,0))
    save('mano')

    # Frog with long folded hind legs.
    for x in (3,36):
        oval(leaf,x,26,17,16,ink)
    oval(leaf,12,19,32,24,ink)
    oval('#ffefad',17,24,22,17)
    oval(leaf,6,10,44,23,ink)
    for x in (9,30):
        oval(mint,x,2,17,19,ink)
    oval(mint,8,12,40,17)
    for x in (11,32):
        oval(white,x,5,13,14)
        eye(x+3,8,7,9)
        oval('#ff9683',x,20,9,4)
        rect(leaf,x+4,32,6,11,2,ink,1)
        rect(mint,x+2,39,11,5,2,ink,1)
    line(ink,[(18,23),(23,26),(32,26),(37,23)],2)
    for x in (25,30):
        rect(pine,x,19,2,2)
    save('rana')

    # Puffy cloud with cool blue edges.
    for a,c in [(0,ink),(2,sky)]:
        for x,y,w,h in [(2,17,24,22),(12,6,28,30),(32,13,19,21),(35,20,19,19)]:
            oval(c,x+a,y+a,w-2*a,h-2*a)
        rect(c,12,20,32,19-a)
    for x,y,w,h in [(5,19,19,15),(14,8,24,24),(32,15,16,16),(36,21,15,12)]:
        oval(white,x,y,w,h)
    rect(white,13,23,30,11,3)
    line('#d9faff',[(18,19),(21,15),(25,14)],2)
    save('nube')

    # Seal pup resting on its flippers.
    grey, pearl='#91add2','#dce9fc'
    poly(grey,[(31,28),(41,26),(44,16),(48,13),(50,16),(49,22),(54,20),
               (54,26),(49,32),(36,37)],ink)
    oval(grey,7,18,37,23,ink)
    oval(pearl,10,20,30,18)
    oval(white,10,24,24,14)
    oval(grey,3,3,30,27,ink)
    oval(pearl,5,5,25,22)
    oval(white,9,16,17,11)
    for x in (9,22):
        eye(x,11,5,6)
    oval(ink,14,16,7,5)
    line(ink,[(13,22),(15,23),(17,20),(19,23),(21,22)])
    for y in (19,22):
        line(ink,[(1,y+1),(11,y)])
        line(ink,[(24,y),(34,y+1)])
    for x in (5,25):
        poly(grey,[(x+6,30),(x+11,34),(x+6,42),(x,43),(x,38)],ink,1)
        line(pearl,[(x+6,33),(x+3,39)],2)
    save('foca')

    # Pear with a curved stem.
    line(ink,[(27,12),(30,4),(34,2)],4)
    poly(leaf,[(28,9),(22,10),(15,7),(13,2),(22,2)],ink,1)
    poly('#9ac849',[(10,30),(12,24),(18,18),(22,10),(26,8),(31,8),(35,12),
                    (38,20),(44,26),(45,34),(42,39),(36,43),(20,43),(13,39)],ink)
    oval(mint,13,22,28,18)
    oval(mint,20,12,16,23)
    oval('#e8ff9b',23,11,10,17)
    oval('#eeff9c',15,22,16,14)
    line(white,[(17,31),(18,27),(22,24)],2)
    for x,y in [(31,35),(36,31),(23,38),(33,33),(38,34)]:
        rect(pine,x,y,1,1)
    save('pera')

    # Folded paper map, rivers and a route to an X.
    poly(sky,[(2,5),(19,10),(36,4),(53,9),(53,41),(36,36),(19,42),(2,37)],ink)
    poly('#75cff8',[(19,12),(35,6),(35,34),(19,39)])
    poly(mint,[(4,8),(19,12),(25,10),(18,19),(10,22),(4,21)])
    poly(leaf,[(4,26),(14,24),(21,25),(29,18),(36,17),(46,10),(51,11),
               (51,26),(44,24),(36,30),(28,30),(19,39),(4,35)])
    poly(mint,[(36,17),(46,10),(51,11),(51,26),(44,24),(36,30)])
    for a,b in [(19,11),(36,6)]:
        line('#52899a',[(a,b),(a,b+29)])
        line(milk,[(a+1,b),(a+1,b+29)])
    for x,y in [(9,30),(13,29),(17,29),(21,30),(25,29),(28,26),(30,22),(34,20)]:
        rect(ink,x,y,2,2)
    for color,size in [(ink,4),(coral,2)]:
        line(color,[(38,15),(46,23)],size)
        line(color,[(38,23),(46,15)],size)
    save('mapa')

    # Beach ball with curved colour panels.
    oval(milk,7,2,42,42,ink)
    poly(coral,[(10,17),(14,10),(21,6),(28,4),(34,5),(21,15)])
    poly(aqua,[(22,15),(32,12),(41,12),(45,17),(46,22),(45,28),(38,20),(29,17)])
    poly(gold,[(20,16),(30,20),(36,27),(39,37),(34,40),(27,41),(24,30)])
    poly('#ec66a1',[(18,16),(19,24),(18,32),(16,37),(12,32),(9,25),(12,21)])
    oval(None,7,2,42,42,ink)
    oval(yellow,15,10,11,11,ink,1)
    rect(milk,18,12,4,2,1)
    line(white,[(33,14),(38,15),(41,18)],2)
    save('pelota')

    # Tomato and its five-pointed calyx.
    oval('#d33956',7,8,42,36,ink)
    oval('#ff5f51',9,10,37,29)
    oval('#ff8267',12,13,24,18)
    line(milk,[(13,24),(15,20),(18,18)],2)
    rect(milk,13,27,2,2)
    poly(leaf,[(27,9),(28,2),(32,2),(31,9),(40,7),(35,12),(41,16),
               (31,15),(27,21),(24,15),(15,17),(21,12),(16,7)],ink,1)
    line(mint,[(24,11),(28,12),(31,11)],2)
    save('tomate')

    # Lace-up shoe with a rubber sole and toe cap.
    rect(milk,2,30,52,10,3,ink)
    rect('#e2bdad',5,36,46,2)
    poly(red,[(3,32),(4,11),(11,11),(15,15),(21,14),(23,7),(28,7),
              (35,18),(43,23),(50,25),(53,32)],ink)
    poly(coral,[(6,29),(6,15),(14,19),(21,18),(25,10),(28,11),(32,19),(43,25),(41,29)])
    poly(milk,[(36,31),(38,27),(43,24),(49,26),(51,31)],ink,1)
    for x,y in [(23,16),(27,20),(31,23)]:
        oval(ink,x-2,y-2,5,5)
        line(white,[(x,y),(x+5,y-4)],2)
    line('#ffcfac',[(7,23),(13,27),(20,23)],3)
    save('zapato')
    return art
