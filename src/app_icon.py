"""Small-screen portrait of Chuchi and Pipa for the browser's install icons."""
from pathlib import Path
from PIL import Image

if __package__:
    from . import art
else:
    import art


def _portrait():
    # Keep the native 64-pixel grid. The big eyes, bow and flower survive at 60 px.
    r, o, box, p = art.r, art.o, art.box, art.p
    ink, milk, white = art.ink, art.cream, art.white
    pink, rose, blush = '#ffb3cf', '#ee709c', '#ff7190'
    light, fur, stripe = '#e0ceff', '#c7abff', '#8659b4'
    art.new(64, 64)
    for y,c in enumerate(('#51c0ef','#67cff4','#83def8','#a6ebfc',
                          '#bef9f0','#91e6d9','#67ced1','#4dbbc9')):
        r(0,y*8,64,8,c)
    for x,y in [(36,7),(58,17),(5,47),(21,4)]:
        r(x-2,y,5,1,white)
        r(x,y-2,1,5,white)
    for x,y in [(6,6),(57,9),(35,18),(43,23)]:
        r(x,y,2,2,white)

    # A puffed heart in the space between the two pairs of ears.
    for dx,dy in [(-1,0),(1,0),(0,1),(0,-1)]:
        art.heart(39+dx,7+dy,ink,2)
    art.heart(39,7,'#e23767',2)
    art.heart(40,8,'#ff87a4')
    art.heart(46,8,'#ff87a4')
    r(42,9,3,2,white)
    r(41,11,2,1,white)

    def eyes(x,y):
        for xx in (x,x+15):
            box(xx,y,6,8,2,ink)
            r(xx+1,y+1,2,3,white)
            r(xx+3,y+5,2,1,white)
            r(xx+1,y+6,3,1,'#a35878')

    def smile(x,y):
        r(x-1,y,3,2,ink)
        r(x,y+2,1,2,ink)
        for dx in (-3,1):
            r(x+dx,y+4,3,1,ink)
        for dx in (-4,4):
            r(x+dx,y+3,1,1,ink)

    # Chuchi's upright right ear and folded left ear.
    o(0,34,36,39,ink)
    o(2,36,32,36,pink)
    o(9,43,21,32,white)
    for inset,c in [(0,ink),(2,'#ffdfec'),(4,'#ff86ab')]:
        box(19+inset,1+inset,12-2*inset,25-2*inset,6-inset,c)
        box(7+inset,6+inset,11-2*inset,20-2*inset,5-inset,c)
        box(2+inset,6+inset,16-2*inset,11-2*inset,5-inset,c)
    r(23,4,3,1,white)
    r(22,5,1,4,white)
    r(6,9,3,1,white)
    # His bow peeks out just above Pipa's shoulder.
    for x in (7,16):
        box(x,39,10,9,3,ink)
        box(x+2,41,6,5,1,'#36cabb')
        r(x+3,41,3,2,'#acfff4')
    o(13,40,7,7,ink)
    o(14,41,5,5,'#ffce50')
    r(15,42,2,1,milk)
    box(0,14,39,28,12,ink)
    box(2,16,35,24,10,'#ffdaea')
    box(3,19,33,21,9,pink)
    box(4,26,31,12,6,pink)
    box(12,18,6,2,1,white)
    r(9,20,2,1,white)
    o(9,31,12,9,white)
    o(14,31,12,9,white)
    eyes(7,23)
    smile(17,31)
    for x in (4,24):
        box(x,32,7,3,1,blush)
        r(x+2,32,1,2,'#ffd3c4')
        r(x+5,32,1,2,'#ffd3c4')

    # Pipa leans in, with her striped forehead and a pink flower by her ear.
    o(24,50,37,35,ink)
    o(26,52,33,31,fur)
    box(31,53,21,10,3,ink)
    box(33,55,17,6,2,'#f67595')
    o(37,56,10,10,ink)
    o(39,58,6,6,'#ffc347')
    r(40,59,3,2,white)
    r(41,62,2,2,'#a66442')
    for mirror in (False,True):
        def ear(pts,c):
            p([(84-x,y-2) if mirror else (x+4,y-2) for x,y in pts],c)
        ear([(24,43),(25,26),(27,23),(30,23),(40,32)],ink)
        ear([(26,40),(27,27),(28,25),(29,25),(39,34)],light)
        ear([(28,36),(29,28),(36,34)],'#f78283')
        ear([(29,37),(30,31),(34,35)],'#ffb6a2')
    box(21,29,43,29,13,ink)
    box(23,31,39,25,11,light)
    box(24,33,37,23,11,fur)
    for x,h in ((35,4),(40,7),(45,4)):
        box(x,31,3,h,1,stripe)
    for x in (24,56):
        r(x,42,5,2,stripe)
        r(x,46,5,2,stripe)
    box(32,47,21,9,4,milk)
    eyes(32,40)
    smile(42,47)
    for x in (28,50):
        box(x,48,7,3,1,'#ff8c80')
        r(x+2,48,1,2,'#ffd0a2')
        r(x+5,48,1,2,'#ffd0a2')
    petals = [(55,30),(51,33),(59,33),(53,37),(57,37)]
    for radius,c in [(4,ink),(3,'#ff87ae')]:
        for x,y in petals:
            o(x-radius,y-radius,2*radius,2*radius,c)
    o(52,30,7,7,'#ac475e')
    o(53,31,5,5,'#ffdc62')
    r(54,32,2,1,white)
    # A little paw wraps around her cheek.
    o(13,48,15,19,ink)
    o(15,50,11,15,white)
    o(19,56,5,5,blush)
    for x,y in [(17,54),(20,52),(23,53)]:
        o(x,y,2,2,'#ff94a9')
    return art.im.convert('RGB')


def build_icons():
    """Export opaque square app icons without adding anything to the DGUS atlas."""
    previous = art.im, art.d
    try:
        icon = _portrait()
    finally:
        art.im, art.d = previous
    out = Path(__file__).resolve().parents[1] / 'icons'
    out.mkdir(exist_ok=True)
    for stem,size in [('apple-touch-icon',180),('icon-192',192),('icon-512',512)]:
        icon.resize((size,size),Image.Resampling.NEAREST).save(out/(stem+'.png'),optimize=True)


if __name__ == '__main__':
    build_icons()
