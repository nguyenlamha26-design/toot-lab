# TOOT LAB — les 18 aliments. blender -b --factory-startup -P aliments.py -- <dossier rendus> [beans egg…]
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', '..', '..', 'bop-pop', 'outils', 'blender')]
from base import *
from base import arguments
A = arguments(); D = A[0]; R = random.Random(4); F = {}
def f(g): F[g.__name__.strip('_')] = g; return g
def bol(c): tour(0, 0, -.8, [(0, 0), (.42, 0), (.46, .06), (.86, .5), (1.0, .84), (1.03, .88), (.97, .86), (.8, .5), (0, .3)], laque(c))
def pile(n, r0, z0, m, geste):                                    # tas arrondi
    for k in range(n): a = k * 2.399; r = r0 * math.sqrt((k + .5) / n); geste(r * math.cos(a), r * math.sin(a), z0 + .3 * (1 - (r / r0) ** 2), m[k % len(m)])
@f
def beans():
    bol('#ffb92e'); bille(0, 0, -.16, .88, mat('#8f2415', .3, coat=.8), (1, 1, .25))
    pile(46, .8, -.02, [mat(c, .22, coat=.9) for c in ('#b5361f', '#9c2b1c', '#c8492a')], lambda x, y, z, m: bille(x, y, z, .13, m, (1.45, .85, .8), (R.uniform(-.5, .5), R.uniform(-.5, .5), R.uniform(0, 3))))
@f
def broccoli():
    t = mat('#a9d86a', .5, sss=.15); v = [mat(c, .75, coat=0) for c in ('#3f9a3c', '#2f8636', '#55ad44')]; cyl(0, 0, -.55, .25, .9, t, .32, .06)
    for x, y, z, r in ((0, -.1, .55, .48), (-.55, 0, .2, .4), (.55, 0, .2, .4), (-.25, -.42, .15, .36), (.3, -.4, .12, .36), (0, .35, .35, .4)):
        fil([(0, 0, -.35), (x * .6, y * .6, z - .3), (x, y, z)], .13, t); bille(x, y, z, r * .85, v[1])
        for k in range(46): h = 1 - 1.5 * (k + .5) / 46; a = k * 2.399; q = math.sqrt(1 - h * h); bille(x + r * q * math.cos(a) * .92, y + r * q * math.sin(a) * .92, z + r * h * .92, r * .2, v[k % 3])
@f
def cabbage():
    m = [mat(c, .45, coat=.4, sss=.15) for c in ('#c9ea8c', '#9fd362', '#7cbd4c')]; bille(0, 0, 0, .8, m[0])
    for k in range(9):
        a = k * TAU / 9 + .2; e = k % 3; o = bille(.16 * math.cos(a), .16 * math.sin(a), -.12 - .04 * e, .84, m[1 + k % 2], (.98, .98, .95)); d = o.modifiers.new('d', 'DISPLACE'); x = bpy.data.textures.new('t', 'CLOUDS'); x.noise_scale = .5; d.texture = x; d.strength = .22; d.texture_coords = 'GLOBAL'
    b = mat('#eef8c9', .5)
    for a in (-1.2, -.55, 0, .55, 1.2): fil([(0, -1.0, -.75), (.35 * math.sin(a), -1.04, -.2), (.8 * math.sin(a), -.85, .35)], .026, b, rayons=[1.6, 1, .3])
@f
def onion():
    m = mat('#b0447e', .2, coat=1); tour(0, 0, -.8, [(0, 0), (.2, .02), (.7, .3), (.9, .75), (.72, 1.15), (.26, 1.4), (.1, 1.62), (.05, 1.85), (0, 1.9)], m)
    for k in range(18): a = k * TAU / 18; fil([(q * math.cos(a), q * math.sin(a), z - .8) for q, z in ((.2, .03), (.69, .32), (.86, .75), (.7, 1.13), (.27, 1.38))], .014, mat('#7a2356', .3))
    for k in range(12): a = k * TAU / 12; fil([(0, 0, -.76), (.16 * math.cos(a), .16 * math.sin(a), -.84), (.28 * math.cos(a), .28 * math.sin(a), -.9)], .014, mat('#e6cfa0', .7))
@f
def garlic():
    m = mat('#fff6ea', .4, coat=.4, sss=.15)
    for k in range(7): a = k * TAU / 7 - PI / 2; bille(.36 * math.cos(a), .36 * math.sin(a), -.2, .5, m, (.85, .85, 1.15), (.0, .0, a))
    tour(0, 0, .05, [(0, 0), (.5, .02), (.3, .3), (.12, .55), (.1, .9), (.12, 1.0), (0, 1.0)], m); v = mat('#d5a2c4', .5)
    for k in range(7): a = (k + .5) * TAU / 7 - PI / 2; fil([(.62 * math.cos(a), .62 * math.sin(a), -.45), (.64 * math.cos(a), .64 * math.sin(a), -.1), (.3 * math.cos(a), .3 * math.sin(a), .38)], .016, v)
@f
def egg():
    b = mat('#fffdf6', .25, coat=.8, sss=.15); o = fondre([bille(.75 * k * math.cos(a), .72 * k * math.sin(a), -.3, .42, b, (1, 1, .32)) for a, k in ((0, .9), (.9, 1), (1.8, .8), (2.7, 1.05), (3.6, .85), (4.5, 1), (5.4, .9), (0, 0))], .03, 14, b)
    bille(.06, -.05, -.16, .4, mat('#ffad14', .1, coat=1, sss=.2), (1, 1, .72)); o.location.z -= .02
@f
def steak():
    P = [(-.95, .1), (-.85, .5), (-.4, .72), (.1, .6), (.55, .68), (.95, .4), (1.0, -.05), (.75, -.5), (.25, -.62), (-.2, -.5), (-.65, -.45)]; m = mat('#8a3b24', .35, coat=.6); o = plaque(P, .4, mat('#f3d9b0', .4, coat=.5), rot=A_PLAT, bev=.13)
    plaque([(x * .86, y * .84) for x, y in P], .45, m, rot=A_PLAT, bev=.1); g = mat('#3e170f', .6)
    for k in range(-1, 3): c = [(k * .3 - .15 + t, .03 + t * 1.0) for t in (-.24, .24)]; fil([(x, y, .235) for x, y in c], .04, g)
    bloc(-.05, .02, .33, .3, .3, .14, mat('#ffe27a', .2, coat=.8, sss=.2), .04, (0, 0, .4))
@f
def milk():
    v = mat('#dff4ff', .03, coat=1, alpha=.28); tour(0, 0, -.95, [(0, 0), (.5, 0), (.53, .04), (.64, 1.8), (.66, 1.84), (.62, 1.8), (.5, .1), (0, .08)], v); tour(0, 0, -.88, [(0, 0), (.47, 0), (.49, .04), (.585, 1.42), (.57, 1.46), (0, 1.46)], mat('#ffffff', .3, coat=.5, emi=.12))
    fil([(.15, -.05, .4), (.35, 0, 1.0), (.42, 0, 1.12), (.75, 0, 1.3)], .06, laque('#ff5a7a'))
@f
def icecream():
    c = mat('#e3a052', .6); cyl(0, 0, -.55, .06, 1.1, c, .48, .03); n = mat('#b87430', .6)
    for s in (-1, 1):
        for k in range(8): a0 = k * TAU / 8; fil([((.07 + .42 * t) * math.cos(a0 + s * t * 1.6), (.07 + .42 * t) * math.sin(a0 + s * t * 1.6), -1.09 + 1.08 * t) for t in np.linspace(0, 1, 7)], .018, n)
    for x, z, r, h in ((-.27, .22, .42, '#ff9cc4'), (.29, .2, .42, '#fff1cf'), (0, .72, .44, '#8a5333')):
        m = mat(h, .5, sss=.2); bille(x, 0, z, r, m); [bille(x + r * .95 * math.cos(a), r * .95 * math.sin(a), z - r * .35, .1, m) for a in np.linspace(0, TAU, 14)]
    bille(.02, -.05, 1.22, .14, laque('#e8203f')); fil([(.02, -.05, 1.33), (.1, -.05, 1.5), (.24, -.05, 1.58)], .018, mat('#5f8f35'))
@f
def cheese():
    m = mat('#ffc42e', .4, coat=.3, sss=.15); o = plaque([(-1.0, -.35), (.85, -.72), (.85, .55)], .9, m, rot=A_PLAT, bev=.05)
    for i, (x, y, z, r) in enumerate(((-.1, -.53, .1, .17), (.45, -.64, -.15, .15), (.35, -.62, .24, .09), (-.5, -.45, -.1, .1), (.25, -.1, .45, .17), (-.35, -.18, .45, .11), (.6, .1, .45, .1), (.62, -.3, .45, .08))):
        b = bille(x, y, z, r, None); d = o.modifiers.new(f'b{i}', 'BOOLEAN'); d.object = b; d.operation = 'DIFFERENCE'; b.hide_render = True
@f
def soda():
    tour(0, 0, -1.0, [(0, 0), (.4, 0), (.44, .03), (.54, .16), (.54, .2), (.54, 1.66), (.54, 1.7), (.46, 1.86), (.45, 1.9)], mat('#ff3d4f', .2, .3, coat=1)); cyl(0, 0, .88, .45, .04, mat('#d4dae6', .25, .9)); tore(0, 0, .9, .44, .03, mat('#e6ebf4', .2, .9)); fil([(-.1, -.1, .93), (-.1, -.3, .94), (.1, -.3, .94), (.1, -.1, .93)], .025, mat('#c2c9d6', .2, .9), True)
    R.seed(9); [bille(.545 * math.sin(a), -.545 * math.cos(a), R.uniform(-.7, .6), R.uniform(.05, .13), laque('#ffffff'), (1, .25, 1), (0, 0, a)) for a in np.linspace(-1.35, 1.35, 13)]
@f
def gum():
    for k, c in enumerate(('#6fe0d0', '#ff8fc0', '#6fe0d0')): bloc(0, .16 * k - .16, -.2 + k * .3, 1.7, .5, .2, mat(c, .4, coat=.4, sss=.1), .06, (.25, .1 * (k - 1), .1 * (k - 1)))
    bille(.55, -.55, .62, .42, mat('#ff8fc0', .08, coat=1, sss=.2))
@f
def apple():
    tour(0, 0, -.8, [(0, .16), (.2, .06), (.42, 0), (.74, .3), (.93, .85), (.82, 1.32), (.48, 1.54), (.2, 1.46), (0, 1.3)], mat('#ee2b3b', .15, coat=1)); fil([(0, 0, .5), (.02, 0, .8), (.12, 0, 1.0)], .04, mat('#6b4123', .7)); bille(.36, 0, .92, .28, mat('#6cc04a', .4), (1.1, .5, .22), (0, -.45, 0))
@f
def prunes():
    m = [mat(c, .28, coat=.8) for c in ('#4a2154', '#5c2a5c', '#3c1a49')]
    for k, (x, y, z) in enumerate(((-.55, -.1, -.4), (.5, -.15, -.4), (0, .4, -.35), (-.03, -.2, .2))):
        o = bille(x, y, z, .52, m[k % 3], (1.15, .95, .78), (0, .1 * k, k)); d = o.modifiers.new('d', 'DISPLACE'); t = bpy.data.textures.new('t', 'STUCCI'); t.noise_scale = .22; d.texture = t; d.strength = .11; d.texture_coords = 'GLOBAL'
@f
def bread():
    P = [(-.8, -.75), (.8, -.75), (.8, .15), (.93, .4), (.8, .72), (.4, .84), (-.4, .84), (-.8, .72), (-.93, .4), (-.8, .15)]
    for k in (1, 0): y = k * .42; plaque(P, .3, mat('#b8692c', .6), (k * .22, y, k * .05), bev=.09); plaque([(x * .88, z * .88) for x, z in P], .33, mat('#ffe3ae', .8, coat=0, sss=.1), (k * .22, y, k * .05), bev=.04)
@f
def rice():
    bol('#38b6d8'); bille(0, 0, -.2, .9, mat('#fffdf5', .5), (1, 1, .55)); m = [mat(c, .4, coat=.3, sss=.15) for c in ('#ffffff', '#fff8ea')]
    for k in range(420): a = k * 2.399; h = k / 420; q = math.sqrt(1 - (1 - h) ** 2); bille(.9 * q * math.cos(a), .9 * q * math.sin(a), -.2 + .5 * (1 - h), .05, m[k % 2], (2.2, .9, .9), (R.uniform(-.6, .6), R.uniform(-.6, .6), R.uniform(0, 3)))
@f
def potato():
    m = mat('#c98f4e', .7, coat=.1); o = bille(0, 0, -.1, .85, m, (1.25, .85, .8), (0, -.15, .2)); d = o.modifiers.new('d', 'DISPLACE'); t = bpy.data.textures.new('t', 'CLOUDS'); t.noise_scale = .7; d.texture = t; d.strength = .2; d.texture_coords = 'GLOBAL'
    for x, z in ((-.5, .1), (.1, .25), (.55, -.05), (-.1, -.3), (-.7, -.25), (.3, -.45)): p, n = sur_face(o, x, z); bille(*p, .05, mat('#8a5a2c', .8), (1.6, .5, .7))
@f
def chili():
    fil([(-.75, 0, .62), (-.35, -.05, .5), (.15, -.08, .1), (.5, -.05, -.45), (.95, 0, -.75)], .33, mat('#ec1c24', .12, coat=1), rayons=[.75, 1, .9, .55, .06]); v = mat('#4f9e35', .4, coat=.4); bille(-.82, 0, .66, .27, v, (.7, 1, 1), (0, .3, 0)); fil([(-.9, 0, .7), (-1.15, 0, .85), (-1.2, 0, 1.08)], .07, v)
if __name__ == '__main__':
    for n, g in F.items():
        if len(A) > 1 and n not in A[1:]: continue
        vider(); studio(1); g(); plat = n in ('egg', 'steak', 'beans', 'rice', 'cheese'); camera((0, -11, 9 if plat else 4), (0, 0, .15 if n in ('icecream', 'milk', 'garlic') else -.1 if plat else 0), 100, 3.0 if n in ('icecream', 'chili') else 2.6); rendre(f'{D}/food/{n}.webp', 320, 320, 48)
