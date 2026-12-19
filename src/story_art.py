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
    return art
