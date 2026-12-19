"""Paired storybook motifs at the same two-to-one scale as the reading cards."""
from PIL import Image, ImageDraw


def story_art():
    art = {}
    image = Image.new('RGBA', (56, 46))
    pen = ImageDraw.Draw(image)
    ink, milk, white = '#492f46', '#fff4d8', '#fffef9'
    yellow, gold, orange, toast = '#ffe461', '#ffb338', '#fb873f', '#b35741'
    rose, coral, red = '#ff99b0', '#ff6578', '#c43d5a'
    sky, aqua, sea = '#a4edff', '#50ccea', '#3876a5'
    kraft, honey, tape, wood = '#de8b53', '#ffc478', '#ffe4a6', '#894052'

    def save(name):
        art[name] = image.resize((112, 92), Image.Resampling.NEAREST)
        image.paste((0, 0, 0, 0), (0, 0, 56, 46))

    def oval(color, x, y, w, h, edge=None, size=2):
        pen.ellipse((x, y, x+w-1, y+h-1), color, edge, size)

    def rect(color, x, y, w, h, radius=0, edge=None, size=2):
        pen.rounded_rectangle((x, y, x+w-1, y+h-1), radius, color, edge, size)

    def poly(color, points, edge=None, size=2):
        pen.polygon(points, color, edge, size)

    def line(color, points, width=1):
        pen.line(points, color, width, joint='curve')

    def shine(x, y, color=gold):
        poly(color, [(x,y-4),(x+1,y-1),(x+3,y),(x+1,y+1),(x,y+4),
                     (x-1,y+1),(x-3,y),(x-1,y-1)])
        rect(milk, x,y,1,1)

    def puddle(boat=False):
        # The same rippling water at two viewing angles.
        shapes = ([(1,29,25,11),(9,25,37,17),(29,27,26,12),(18,34,27,10)] if boat else
                  [(1,17,26,18),(9,8,35,27),(24,13,31,23),(14,22,32,19)])
        for pad,color in [(0,ink),(2,sea),(3,aqua)]:
            for x,y,w,h in shapes:
                oval(color, x+pad,y+pad,w-pad*2,h-pad*2)
        for x,y,w,h in shapes:
            oval(sky,x+4,y+3,w-9,h-7)
        if boat:
            line(sea, [(10,33),(15,35),(38,35),(46,33)])
            line(white, [(16,37),(31,37)])
            line(white, [(39,36),(45,35)])
            rect(aqua,23,39,14,2,1)
        else:
            oval(aqua, 9,14,38,19)
            oval(sky, 11,15,34,16)
            # Interrupted sun disc and broken bands of reflected light.
            for x,y,dx,dy in [(27,12,0,2),(18,15,2,2),(36,15,-2,2),
                              (14,22,4,0),(37,22,4,0),(19,28,2,-2),(36,28,-2,-2)]:
                line(orange,[(x,y),(x+dx,y+dy)],2)
            oval(gold,20,15,15,13)
            oval(yellow,21,16,13,10)
            rect(milk,24,17,6,2,1)
            rect(sky,19,23,18,1)
            rect(sky,20,26,8,1)
            rect(yellow,25,28,10,1)
            rect(gold,21,30,11,1)
            rect(milk,26,33,8,1)
            rect(white,18,35,9,1)
            rect(white,5,26,6,1)
            shine(12,21,white)
            shine(45,26,white)

    puddle()
    save('charco')

    puddle(boat=True)
    # A red pennant, a central fold, and two overlapping paper flaps.
    rect(ink,26,2,3,22,1)
    poly(red,[(28,3),(43,7),(28,12)],ink,1)
    poly(coral,[(29,4),(39,7),(29,7)])
    poly('#b29bd8',[(6,18),(27,22),(49,18),(40,32),(16,32)],ink)
    poly(milk,[(12,29),(27,12),(43,29)],ink)
    poly('#ffd998',[(28,16),(39,28),(28,27)])
    line('#d0986b',[(27,15),(27,25)])
    poly('#e5deff',[(5,17),(38,31),(38,33),(15,33)],ink)
    poly(white,[(17,31),(50,17),(40,33),(17,33)],ink)
    line('#b39bdb',[(24,31),(43,23)])
    rect(white,7,32,6,1)
    rect(milk,45,31,5,1)
    save('barco')

    def tape_strip(x,y):
        poly(tape,[(x,y),(x+5,y),(x+5,y-6),(x+4,y-5),
                   (x+3,y-6),(x+1,y-5),(x,y-6)])
        line(milk,[(x+1,y-3),(x+1,y-1)])

    # Lid flaps fold out from the four sides of a corrugated carton.
    poly(honey,[(9,15),(3,7),(22,3),(28,10)],ink)
    poly(honey,[(27,10),(34,3),(52,8),(46,16)],ink)
    poly(wood,[(9,15),(27,9),(46,15),(31,24)],ink)
    poly(toast,[(12,15),(27,11),(27,20)])
    poly(honey,[(9,15),(31,21),(31,43),(9,37)],ink)
    poly(kraft,[(30,21),(46,15),(46,37),(30,43)],ink)
    poly(kraft,[(11,18),(30,22),(30,34),(11,28)])
    poly(toast,[(32,22),(44,18),(44,29),(32,34)])
    poly('#ffcf89',[(9,15),(31,21),(24,31),(1,24)],ink)
    poly(honey,[(30,21),(46,15),(54,24),(37,31)],ink)
    line(tape,[(9,17),(27,22)],2)
    line(tape,[(33,22),(45,18)])
    tape_strip(17,37)
    line(toast,[(11,32),(14,33)])
    line(toast,[(11,34),(13,35)])
    line('#973c47',[(38,34),(42,32)],2)
    save('caja')

    # The cardboard, tape and two little print marks survive the makeover.
    for x,y in [(5,20),(11,8),(47,11),(51,25)]:
        shine(x,y)
    poly(orange,[(20,32),(35,32),(33,40),(30,38),(27,45),(23,39),(21,40)],ink)
    poly(yellow,[(23,34),(31,34),(27,41)])
    poly(milk,[(26,35),(29,35),(27,39)])
    for side in (-1,1):
        def fin(points,color,edge=None):
            poly(color,[(28+side*x,y) for x,y in points],edge)
        fin([(10,20),(18,29),(18,38),(10,33)],red,ink)
        fin([(12,24),(16,30),(16,33),(12,31)],coral)
    rect(kraft,15,12,26,24,2,ink)
    rect(honey,17,15,18,18)
    line(tape,[(18,16),(18,29)])
    tape_strip(25,33)
    for y in (30,32):
        rect(toast,19,y,4,1)
    poly(red,[(13,15),(26,1),(29,1),(42,15)],ink)
    poly(coral,[(17,13),(27,3),(29,5),(26,13)])
    line(rose,[(20,12),(26,6)],2)
    oval(aqua,21,16,14,14,ink)
    oval(sky,23,18,9,8)
    line(white,[(24,23),(28,19)],2)
    rect(white,29,22,2,2)
    save('cohete')

    def chest(opened):
        # Domed top behind a shared gold-banded wooden box.
        top = 4 if opened else 10
        rect(toast,6,top,44,28-top,7,ink)
        if opened:
            rect(gold,8,6,40,19,5)
            rect(wood,10,8,36,16,4,ink)
            rect('#bc5362',12,10,32,12,3)
            rect(wood,7,22,42,7,2,ink)
        else:
            rect(kraft,9,12,38,7,4)
            for y in (16,20):
                line(wood,[(8,y),(47,y)])
            rect(honey,20,13,11,2,1)
            for x in (11,38):
                rect(gold,x,10,7,15,2,ink,1)
                rect(yellow,x+1,12,3,11,1)
                oval(toast,x+2,15,3,3)
        rect(toast,6,24,44,19,3,ink)
        rect(kraft,8,28,40,8)
        for y in (32,37):
            line(wood,[(8,y),(47,y)])
        for x in (11,38):
            rect(gold,x,25,7,17,1,ink,1)
            rect(yellow,x+1,27,3,13)
            for y in (30,36):
                oval(toast,x+2,y,3,3)
        rect(gold,5,24 if opened else 21,46,6,2,ink,1)
        rect(yellow,7,25 if opened else 22,42,2,1)
        for x in (9,44):
            rect(milk,x,25 if opened else 22,2,2)
        if opened:
            rect(gold,23,27,10,6,1,ink,1)
            rect(ink,26,29,4,2,1)
        else:
            poly(gold,[(19,22),(21,19),(25,19),(28,21),(31,19),(35,19),
                       (37,22),(37,27),(28,35),(19,27)],ink)
            poly(yellow,[(21,23),(23,21),(27,23),(24,28),(21,26)])
            oval(ink,25,23,6,5)
            rect(ink,27,26,2,4)

    chest(False)
    save('cofre')

    chest(True)
    poly(red,[(14,9),(19,4),(24,4),(28,8),(32,4),(37,4),(42,9),(42,14),
              (39,18),(28,27),(17,18),(14,14)],ink)
    poly(coral,[(16,9),(20,6),(23,6),(28,11),(33,6),(36,6),(39,9),
                (39,13),(28,23),(16,13)])
    poly(rose,[(16,10),(20,6),(23,6),(27,10),(24,14),(18,14),(16,12)])
    rect(white,19,8,4,2,1)
    rect(milk,18,10,2,2)
    rect(rose,33,8,4,2,1)
    for x,y in [(5,11),(50,7),(44,19),(11,19)]:
        shine(x,y,yellow if 6<x<49 else gold)
    save('tesoro')

    # Dos pipas. The same heart-shaped tile identifies the pot as the plant grows.
    leaf, moss, light = '#60c975', '#297862', '#bbe861'
    for side in (-1, 1):
        def seed(points, color, edge=None):
            poly(color,[(28+side*x,y) for x,y in points],edge)
        seed([(17,5),(21,20),(21,30),(18,36),(12,39),(6,37),
              (2,32),(2,25),(8,15)], '#786984', ink)
        seed([(16,9),(16,19),(12,29),(6,34),(4,30),(5,23)], '#af98ac')
        seed([(17,11),(14,25),(8,33),(6,31),(10,22)], milk)
        seed([(19,20),(19,29),(16,34),(13,35),(16,30)], tape)
        seed([(14,11),(17,8),(18,13)], honey)
    shine(28,9)
    shine(4,17)
    shine(52,17)
    save('pipas')

    def pot():
        poly(toast,[(11,25),(44,25),(41,43),(14,43)], ink)
        poly(orange,[(14,27),(39,27),(37,40),(17,40)])
        line(honey, [(17,30),(18,37)], 2)
        rect(kraft, 9,21,38,8,2,ink)
        rect(honey, 11,23,30,3,1)
        oval(toast, 9,18,38,8,ink)
        oval(ink, 13,20,30,5)
        line(kraft,[(16,22),(20,21),(23,22)])
        rect(kraft,33,21,3,1)
        poly(milk,[(23,33),(25,31),(27,31),(28,33),(30,31),
                   (32,31),(33,33),(33,35),(28,39),(23,35)])

    pot()
    for x,y in [(12,15),(16,15),(20,14)]:
        oval(ink,x,y,4,4)
        line(ink,[(x+2,y+2),(x,y+5)])
    line(ink,[(20,15),(19,12),(17,11)])
    line(ink,[(20,16),(22,12),(24,12)])
    for x,y in [(36,12),(43,7),(29,14)]:
        poly(aqua,[(x,y-4),(x+2,y),(x+1,y+2),(x-1,y+2),(x-2,y)],sea,1)
        rect(white,x,y,1,1)
    save('maceta')

    pot()
    line(ink,[(28,22),(28,16),(32,13)],5)
    line(leaf,[(28,22),(28,16),(32,13)],2)
    poly(leaf,[(7,6),(15,5),(23,7),(28,12),(28,17),(17,17),(11,14)],ink)
    poly(light,[(10,8),(17,7),(22,9),(25,12),(15,11)])
    line(moss,[(18,12),(25,15)],2)
    poly(leaf,[(29,15),(30,9),(35,5),(41,3),(50,4),(48,11),
               (44,15),(39,17),(32,17)],ink)
    poly(light,[(32,12),(35,8),(41,5),(47,5),(44,9),(36,10)])
    line(moss,[(32,15),(40,11)],2)
    shine(25,6)
    shine(49,18)
    save('brote')

    for side in (-1, 1):
        poly(leaf,[(28+side*x,y) for x,y in
                   [(0,39),(11,29),(24,29),(20,39),(15,42),(7,42)]],ink)
        line(light,[(28+side*9,39),(28+side*19,33)],2)
    rect(leaf,25,26,6,19,1,ink)
    for color, pad in [(ink,0),(orange,2),(yellow,3)]:
        for x,y in [(22,1),(32,4),(37,12),(37,21),(31,28),
                    (21,29),(12,25),(7,17),(9,9),(14,3)]:
            oval(color,x+pad,y+pad,12-2*pad,12-2*pad)
    oval(toast,14,7,28,28,ink)
    oval('#963f40',17,12,22,21)
    for y in range(13,31,4):
        for x in range(18+y%3,39,5):
            if (x-28)**2+(y-21)**2<94:
                rect(honey,x,y,2,2)
    shine(5,9)
    shine(51,5)
    save('girasol')

    # El faro. A single coastal view in clear weather and in the fog.
    blue, violet, foam = '#43509d', '#857bc7', '#d2f3ff'
    def coast(fog):
        rect(violet if fog else blue,1,1,54,44,9,ink)
        for x,y in [(9,7),(21,8),(46,10),(25,18),(36,6),(7,21)]:
            rect(milk,x,y,1,1)
        rect(sea,3,28,50,12)
        rect(sea,6,39,44,3,2)
        for x,y,w in [(4,29,9),(16,29,8),(9,32,8),(5,35,6),(16,34,11),
                      (22,38,9),(10,39,6),(35,40,9),(42,37,8),(34,31,18)]:
            rect(aqua,x,y,w,1)
            rect(foam,x+2,y,3,1)
        poly('#645076',[(20,35),(24,29),(39,27),(47,33),(42,35)],ink)
        if not fog:
            poly('#ffbf56',[(28,13),(4,8),(4,21),(28,16)])
            poly(milk,[(29,14),(4,12),(4,18),(29,15)])
        poly(milk,[(24,30),(27,14),(37,14),(40,30)],ink)
        poly(wood,[(26,28),(27,23),(36,19),(37,24)])
        poly(coral,[(27,27),(28,23),(34,20),(35,24)])
        rect(ink,30,25,4,5,1)
        rect(milk if fog else yellow,26,11,12,8,1,ink)
        rect(ink,24,17,16,2)
        poly(red,[(23,12),(32,4),(41,12)],ink)
        rect(coral,30,9,4,2)
        if fog:
            for x,y,w in [(27,8,21),(6,12,28),(13,16,37),(6,21,22),
                          (22,23,27),(8,26,29),(24,29,23),(5,32,15)]:
                rect('#bcb7e1',x,y,w,5,2)
                rect(foam,x+1,y,w-3,3,1)
        else:
            shine(12,23,milk)
            shine(46,17,yellow)
    coast(False)
    save('faro')
    coast(True)
    save('niebla')

    poly(yellow,[(29,12),(51,2),(53,24),(41,29)])
    poly(milk,[(32,17),(50,7),(51,18),(40,25)])
    poly(blue,[(4,33),(21,18),(33,29),(14,43),(9,42),(4,37)],ink)
    poly(aqua,[(7,33),(21,21),(27,27),(10,39)])
    line(white,[(8,34),(18,26)],2)
    oval(red,15,27,7,6,ink,1)
    poly(blue,[(17,19),(20,12),(27,8),(41,23),(38,30),(29,32)],ink)
    poly(aqua,[(19,19),(22,13),(28,12),(34,21),(25,25)])
    poly(gold,[(23,9),(27,5),(31,6),(44,19),(44,23),(40,27)],ink)
    poly(milk,[(26,9),(28,7),(30,8),(40,18),(36,19)])
    shine(11,11)
    shine(45,34)
    shine(48,9,orange)
    save('linterna')

    # La mancha. Keep the ink outline intact when the whale comes to life.
    def painting(stage):
        rect(milk,1,4,54,38,3,ink)
        rect(sky,5,8,46,30,1)
        oval(yellow,7,10,9,9)
        rect(aqua,5,25,46,13)
        for x in (4,16,28,38):
            oval(aqua,x+1,22,12,8)
            line(white,[(x+2,25),(x+5,23),(x+8,23)])
        for x,y in [(6,31),(15,34),(26,31),(35,35),(43,31)]:
            rect(sea,x,y,6,2,1)
            rect(foam,x+1,y,4,1)
        if not stage:
            return
        oval(ink,10,15,29,18)
        poly(ink,[(30,24),(38,24),(42,21),(44,22),(40,29),(32,31)])
        poly(ink,[(42,24),(36,19),(35,14),(40,15),(43,19),
                  (45,14),(50,12),(49,19),(45,23)])
        for x,y in [(12,16),(16,13),(8,19),(33,13)]:
            oval(ink,x,y,3,3)
        if stage==2:
            oval(white,16,20,6,6)
            oval(ink,17,21,3,3)
            oval(coral,22,25,5,3)
            line(white,[(11,26),(14,28),(18,28),(20,27)])
            line(white,[(23,15),(23,9),(20,6),(18,7)],2)
            line(white,[(24,12),(26,7),(29,7),(30,9)],2)
            oval(white,30,10,3,3)
            shine(44,32,white)
    for stage,name in enumerate(('mar','mancha','ballena')):
        painting(stage)
        save(name)
    return art
