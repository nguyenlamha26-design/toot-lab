# TOOT LAB — les 96 aliments. blender -b --factory-startup -P aliments.py -- <dossier rendus> [beans egg…]
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', '..', '..', 'bop-pop', 'outils', 'blender')]
from base import *
from base import arguments
from mathutils import Euler, Vector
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
@f
def pizza():
    P = [(0, -1.0)] + [(1.62 * math.sin(t), -1.0 + 1.62 * math.cos(t)) for t in np.linspace(-.42, .42, 16)]; plaque(P, .16, mat('#e8b264', .6), rot=A_PLAT, bev=.05); plaque([(x * .9, z * .9 - .06) for x, z in P], .2, mat('#ffd04d', .3, coat=.6, sss=.15), rot=A_PLAT, bev=.06)
    fil([(1.6 * math.sin(t), -1.0 + 1.6 * math.cos(t), .06) for t in np.linspace(-.42, .42, 7)], .15, mat('#c9823a', .6))
    for x, y, r in ((-.2, .2, .2), (.24, .1, .19), (.02, -.3, .17)): cyl(x, y, .13, r, .06, mat('#c4311f', .3, coat=.6), bev=.02)
    for x, y in ((0, .05), (-.38, .4), (.4, .4), (.05, .4)): bille(x, y, .13, .06, mat('#3f8f35', .5), (1.5, .8, .4), (0, 0, x * 9))
@f
def burger():
    p = mat('#d88a35', .35, coat=.5); tour(0, 0, -.85, [(0, 0), (.8, 0), (.9, .1), (.9, .28), (.8, .36), (0, .36)], p); s = mat('#7a3d22', .7); tour(0, 0, -.42, [(0, 0), (.86, 0), (.94, .08), (.94, .24), (.86, .3), (0, .3)], s)
    v = mat('#7ccb45', .4, coat=.4); fil([((.93 + .06 * math.sin(k * 2.5)) * math.cos(k * TAU / 32), (.93 + .06 * math.sin(k * 2.5)) * math.sin(k * TAU / 32), .0 + .05 * math.sin(k * 1.9)) for k in range(32)], .075, v, True); cyl(0, 0, .0, .9, .08, v)
    bloc(0, 0, .09, 1.35, 1.35, .06, mat('#ffc42e', .3, coat=.5), .02, (0, 0, .6)); cyl(0, 0, .17, .88, .12, mat('#e23a28', .2, coat=.8), bev=.05); tour(0, 0, .24, [(0, 0), (.88, 0), (.95, .1), (.86, .42), (.55, .66), (0, .74)], p)
    for k in range(26): a = k * 2.399; q = .75 * math.sqrt((k + .5) / 26); bille(q * math.cos(a), q * math.sin(a), .97 - .45 * q * q, .04, mat('#fff0cf', .5), (1.6, .9, .6), (0, 0, a))
@f
def popcorn():
    maille(lambda b: bmesh.ops.create_cone(b, cap_ends=True, segments=48, radius1=.52, radius2=.74, depth=1.25), (0, 0, -.45), (0, 0, 0), laque('#ffffff'), .02)
    for k in range(12): a = k * TAU / 12; fil([(.535 * math.cos(a), .535 * math.sin(a), -1.05), (.75 * math.cos(a), .75 * math.sin(a), .16)], .075, laque('#ee2f3f'))
    for k in range(34):
        a = k * 2.399; q = .68 * math.sqrt((k + .5) / 34); z = .2 + .55 * (1 - (q / .7) ** 2); m = mat(['#fff6d8', '#ffeaa6'][k % 2], .7, coat=.1, sss=.2); [bille(q * math.cos(a) + R.uniform(-.09, .09), q * math.sin(a) + R.uniform(-.09, .09), z + R.uniform(-.06, .09), .1, m) for _ in range(4)]
@f
def corn():
    m = [mat(c, .25, coat=.7, sss=.2) for c in ('#ffd02e', '#ffc21a', '#ffdd55')]; bille(0, 0, .1, .4, m[1], (1, 1, 2.2))
    for j in range(17):
        z = -.72 + j * .105; r = .43 * math.sqrt(max(.03, 1 - ((z - .0) / 1.08) ** 2))
        for i in range(15): a = i * TAU / 15; bille(r * math.cos(a), r * math.sin(a), z + .12, .078, m[(i * 3 + j) % 3], (.9, 1.1, .85), (0, 0, a))
    v = mat('#69b83c', .5, coat=.3)
    for s, a in ((-1, .3), (1, -.3), (-1, 1.2), (1, -1.2)): bille(s * .36, -.22 if abs(a) < 1 else .2, -.55, .3, v, (.5, .35, 2.0), (0, -s * .3, a))
@f
def lentils():
    bol('#7b5bd6'); bille(0, 0, -.16, .88, mat('#b5622a', .4, coat=.6), (1, 1, .25)); pile(150, .82, -.04, [mat(c, .35, coat=.6) for c in ('#d2793a', '#b8662c', '#e39149')], lambda x, y, z, m: bille(x, y, z, .085, m, (1, 1, .42), (R.uniform(-.7, .7), R.uniform(-.7, .7), 0)))
    for x, y in ((-.05, 0), (.1, -.1), (.02, .1)): bille(x, y, .37, .11, mat('#4faf3c', .5), (1.4, .7, .3), (0, .2, x * 20))
@f
def cauliflower():
    c = mat('#fff4d6', .8, coat=0, sss=.2)
    for i in range(24): h = 1 - .95 * (i + .5) / 24; a = i * 2.399; q = math.sqrt(1 - h * h); X, Y_, Z = .56 * q * math.cos(a), .56 * q * math.sin(a), .12 + .5 * h; [bille(X + .12 * math.cos(j * 2.4) * (j / 7) ** .5, Y_ + .12 * math.sin(j * 2.4) * (j / 7) ** .5, Z + .05 * (1 - j / 7), .105, c) for j in range(8)]
    bille(0, 0, .02, .56, c); v = mat('#8cc957', .5, coat=.3); b = mat('#dff0b8', .5)
    for k in range(7): a = k * TAU / 7 - PI / 2; bille(.6 * math.cos(a), .6 * math.sin(a), -.28, .42, v, (.28, .85, 1.25), (0, .5, a)); fil([(.3 * math.cos(a), .3 * math.sin(a), -.75), (.72 * math.cos(a), .72 * math.sin(a), -.3), (.92 * math.cos(a), .92 * math.sin(a), .12)], .03, b)
@f
def asparagus():
    v = mat('#7dbb4a', .4, coat=.4); w = mat('#5a8f3f', .5)
    for x, y, a, h in ((-.36, 0, -.12, 0), (-.12, -.12, -.04, .12), (.14, -.1, .05, .04), (.38, 0, .13, -.06), (0, .14, 0, .16)):
        o = [(x + a * t * 1.2, y, -1.0 + t * 1.55 + h) for t in (0, .5, 1)]; fil(o, .115, v, rayons=[1, 1, .95]); tx, tz = o[-1][0], o[-1][2]; bille(tx + a * .15, y, tz + .16, .15, w, (.95, .95, 2), (0, a, 0))
        for k in range(9): b = k * 2.4; bille(tx + a * .15 + .11 * math.cos(b), y + .11 * math.sin(b), tz + k * .045, .06, v, (.8, .8, 1.7), (0, a, 0))
    for d in (-.03, .05): tore(0, 0, -.45 + d, .5, .035, laque('#ee3f55'), e=(1, .55, 1))
@f
def mushrooms():
    for x, y, e, c in ((-.3, .1, 1.0, '#d9a066'), (.55, -.25, .68, '#c98b52')): tour(x, y, -.85, [(0, 0), (.2 * e, 0), (.24 * e, .1 * e), (.19 * e, .5 * e), (.24 * e, .85 * e), (0, .85 * e)], mat('#fff2dc', .6, sss=.2)); tour(x, y, -.85 + .72 * e, [(0, .08 * e), (.5 * e, .02 * e), (.72 * e, .06 * e), (.7 * e, .3 * e), (.45 * e, .62 * e), (0, .74 * e)], mat(c, .35, coat=.5))
@f
def banana():
    j = mat('#ffd92e', .35, coat=.5, sss=.1)
    for d, y in ((0, 0), (.24, .3)): fil([(-.95, y, .45 + d), (-.7, y, -.1 + d), (-.1, y, -.48 + d), (.55, y, -.32 + d), (.98, y, .22 + d)], .25, j, rayons=[.35, .9, 1.08, .95, .32]); bille(1.02, y, .3 + d, .075, mat('#4a3320', .7))
    fil([(-.95, 0, .45), (-1.0, .1, .72), (-.95, .2, .9)], .1, mat('#a8a02a', .5)); fil([(-.95, .3, .69), (-.95, .2, .9)], .09, mat('#a8a02a', .5))
@f
def watermelon():
    d = lambda r: [(r * math.cos(t), r * math.sin(t) + .55) for t in np.linspace(PI, TAU, 40)]
    for k, (r, c) in enumerate(((1.12, '#2f9a48'), (1.02, '#e2f5bd'), (.95, '#ff4256'))): plaque(d(r), .5 + k * .014, mat(c, .25, coat=.7, sss=.12), rot=(0, 0, .25), bev=.03)
    for x, z in ((-.5, .32), (-.18, .3), (.18, .3), (.5, .32), (-.33, 0), (0, -.02), (.33, 0), (0, .5), (0, -.27)): bille(x * math.cos(.25) + .27 * math.sin(.25), x * math.sin(.25) - .27 * math.cos(.25), z, .05, laque('#2b1622'), (.75, .5, 1.35), (0, 0, .25))
@f
def mango():
    m = mat('#ffa726', .25, coat=.8, sss=.15); t = m.node_tree; b = t.nodes['Principled BSDF']; g = t.nodes.new('ShaderNodeTexCoord'); s = t.nodes.new('ShaderNodeSeparateXYZ'); r = t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = lin('#ffc22e'); r.color_ramp.elements[1].color = lin('#ea3f35'); r.color_ramp.elements.new(.55).color = lin('#ff9a2a'); t.links.new(g.outputs['Generated'], s.inputs[0]); t.links.new(s.outputs[0], r.inputs[0]); t.links.new(r.outputs[0], b.inputs['Base Color'])
    fondre([bille(-.1, 0, 0, .75, None, (1.15, .85, 1)), bille(.4, 0, .22, .55, None)], .03, 12, m); fil([(.62, 0, .7), (.7, 0, .95)], .05, mat('#6b4123', .7)); bille(.36, 0, 1.0, .3, mat('#58b043', .4), (1.2, .5, .2), (0, .3, 0))
@f
def avocado():
    def poire(k): return [(k * (.62 + .16 * math.cos(t)) * math.sin(t) * 1.12, k * -1.0 * math.cos(t) * .98) for t in np.linspace(0, TAU, 60, endpoint=False)]
    for k, (e, ep, c, r) in enumerate(((1, .55, '#33521f', .5), (.92, .575, '#9ccc4a', .4), (.82, .59, '#f3efa0', .4))): plaque(poire(e), ep, mat(c, r, coat=.4, sss=.1), rot=(0, 0, .2), bev=.04)
    bille(.06, -.27, -.3, .33, mat('#8a4b22', .2, coat=1), (1, .65, 1.05))
@f
def yogurt():
    tour(0, 0, -.9, [(0, 0), (.55, 0), (.58, .04), (.74, 1.2), (.8, 1.24), (.8, 1.3), (.72, 1.3), (.7, 1.15), (0, 1.12)], laque('#5b8df6')); w = mat('#ffffff', .4, coat=.4, sss=.2); bille(0, 0, .3, .7, w, (1, 1, .28)); tour(0, 0, .4, [(0, 0), (.45, 0), (.34, .16), (.14, .28), (.04, .42), (0, .43)], w)
    for x, y, c in ((-.38, -.25, '#3a4fae'), (.4, -.2, '#e83050'), (.05, -.5, '#3a4fae'), (.3, .3, '#3a4fae'), (-.25, .3, '#e83050')): bille(x, y, .5, .13, laque(c))
    for x, z in ((-.25, -.3), (.05, -.45), (.3, -.25)): plaque(etoile(.13, .55), .04, laque('#ffffff'), (x, -.66 - (z + .9) * .05, z), (-.1, 0, x * 1.4), .01)
@f
def oatmeal():
    bol('#ff7a59'); bille(0, 0, -.14, .9, mat('#e9cfa0', .7, sss=.1), (1, 1, .36)); pile(110, .8, -.02, [mat(c, .75, coat=0) for c in ('#f3deb4', '#e6c890', '#dbb878')], lambda x, y, z, m: bille(x, y, z - .08, .09, m, (1.3, .9, .35), (R.uniform(-.4, .4), R.uniform(-.4, .4), R.uniform(0, 3))))
    for x, y, c, r in ((-.3, -.25, '#3a4fae', .13), (-.1, -.42, '#3a4fae', .12), (.2, -.3, '#e83050', .14), (.02, -.12, '#3a4fae', .12), (.36, -.05, '#e83050', .13)): bille(x, y, .26, r, laque(c))
@f
def sparkling():
    v = mat('#dff4ff', .03, coat=1, alpha=.25); tour(0, 0, -.95, [(0, 0), (.5, 0), (.53, .04), (.6, 1.8), (.62, 1.84), (.58, 1.8), (.48, .1), (0, .08)], v); tour(0, 0, -.88, [(0, 0), (.46, 0), (.48, .04), (.54, 1.4), (0, 1.42)], mat('#8fdcff', .05, coat=1, alpha=.5)); R.seed(3)
    for k in range(38): a = R.uniform(-PI, 0); bille(.5 * math.cos(a), .5 * math.sin(a), R.uniform(-.8, .5), R.uniform(.02, .055), mat('#ffffff', .1, coat=1, emi=.4))
    cyl(.5, -.05, .92, .34, .08, mat('#ffe14d', .3, coat=.6), bev=.03, rot=(PI / 2, .3, 0)); cyl(.5, -.1, .92, .28, .03, mat('#fff7b8', .4), bev=.01, rot=(PI / 2, .3, 0)); bloc(-.12, -.1, .52, .3, .3, .3, mat('#eafaff', .05, coat=1, alpha=.6), .05, (.3, .4, .2))
@f
def kimchi():
    bol('#3a3f55'); m = [mat(c, .22, coat=.9, sss=.1) for c in ('#e8452a', '#ff7a45', '#f3d9a0', '#d8331a')]
    for k in range(30): a = k * 2.399; q = .72 * math.sqrt((k + .5) / 30); z = .02 + .36 * (1 - (q / .75) ** 2); o = bille(q * math.cos(a), q * math.sin(a), z, .2, m[k % 4], (1.4, .9, .28), (R.uniform(-.6, .6), R.uniform(-.6, .6), R.uniform(0, 3)))
    for k in range(9): a = k * 2.4; fil([(.45 * math.cos(a) - .12, .45 * math.sin(a), .3), (.45 * math.cos(a), .45 * math.sin(a) - .06, .38), (.45 * math.cos(a) + .13, .45 * math.sin(a), .3)], .025, mat('#4fae3f', .4))
@f
def durian():
    m = mat('#b3b83a', .5, coat=.2); bille(0, 0, 0, .72, m, (1, .95, 1.12))
    for k in range(230):
        h = 1 - 2 * (k + .5) / 230; a = k * 2.39996; q = math.sqrt(1 - h * h); n = Vector((q * math.cos(a), q * math.sin(a), h)); p = Vector((n.x * .74, n.y * .7, n.z * .83)); maille(lambda b: bmesh.ops.create_cone(b, cap_ends=True, segments=8, radius1=.105, radius2=.006, depth=.24), p, n.to_track_quat('Z', 'Y').to_euler(), mat(['#c9cc52', '#a9ae35'][k % 2], .5, coat=.2))
    fil([(0, 0, .8), (.03, 0, 1.05), (.1, 0, 1.2)], .1, mat('#7a5a2c', .7))
@f
def pho():
    bol('#ffffff'); tore(0, 0, .05, 1.0, .035, laque('#3f7bd8')); bille(0, 0, -.1, .92, mat('#c98a3e', .08, coat=1), (1, 1, .2)); n = mat('#fffaf0', .35, coat=.5, sss=.2)
    for k in range(16): y = -.5 + k * .055; fil([(-.62 + .02 * (k % 3), y, .06), (-.3, y + .12, .17), (.05, y - .06, .13), (.3, y + .06, .05)], .035, n)
    for x, y in ((.38, -.32), (.52, -.05), (.4, .22)): bille(x, y, .12, .22, mat('#a8604a', .5), (1.2, .85, .22), (.1, .2, x * 3))
    for x, y in ((-.5, .3), (-.2, .45), (.1, .42), (-.1, -.55), (.12, -.2), (-.35, -.05)): tore(x, y, .2, .065, .022, mat('#5fbf45', .4))
    plaque([(.24 * math.cos(t), .24 * math.sin(t)) for t in np.linspace(0, PI, 14)], .08, mat('#8fd14a', .3, coat=.6), (-.45, -.45, .16), (-1.0, 0, -.3), .02); [bille(x, y, .22, .1, mat('#2f8f3c', .5), (1.6, .8, .25), (0, .2, z)) for x, y, z in ((.0, .2, .5), (.12, .28, 2), (-.05, .3, 1.2))]
    for d in (0, .12): fil([(.5 + d, .7, .1), (1.02 + d, .55, .78)], .035, mat('#8a4b22', .4))
def assiette(c='#ffffff', b='#ff8f6b'): tour(0, 0, -.42, [(0, 0), (.75, 0), (1.12, .16), (1.16, .2), (1.1, .21), (.74, .08), (0, .06)], laque(c)); tore(0, 0, -.225, 1.1, .03, laque(b))
@f
def spaghetti():
    assiette('#ffffff', '#3f9a5c'); n = [mat(c, .35, coat=.5, sss=.15) for c in ('#ffd77a', '#f8c65c', '#ffe09a')]; bille(0, 0, -.25, .74, n[1], (1, 1, .42))
    for k in range(46): a = k * 2.399; h = (k + .5) / 46; q = .74 * math.sqrt(h); z = -.2 + .34 * (1 - h); r = .2 + .13 * R.random(); fil([(q * math.cos(a) + r * math.cos(t), q * math.sin(a) + r * math.sin(t), z + .05 * math.sin(2 * t + k)) for t in np.linspace(0, TAU * .8, 9)], .034, n[k % 3])
    s = mat('#d42f1c', .2, coat=.9); fondre([bille(.3 * math.cos(a), .3 * math.sin(a), .16, .2, s, (1.1, 1.1, .5)) for a in np.linspace(0, 5.2, 6)] + [bille(0, 0, .22, .3, s, (1, 1, .55))], .03, 8, s)
    for x, y in ((-.2, -.1), (.2, -.14), (.02, .18)): bille(x, y, .4, .17, mat('#7d3c20', .5, coat=.5))
    for x, r in ((-.05, .5), (.09, -.6)): bille(x, -.02, .57, .13, mat('#3fa544', .4, coat=.4), (1.3, .7, .3), (0, r, r))
@f
def sushi():
    bloc(0, 0, -.5, 2.3, 1.35, .12, mat('#a8683a', .5, coat=.3), .04); w = [mat(c, .45, coat=.3, sss=.15) for c in ('#ffffff', '#fff6e6')]
    for x, c in ((-.55, '#ff7a4a'), (.45, '#ff5668')):
        bille(x, .26, -.2, .3, w[0], (1.35, .85, .78))
        for k in range(110): h = 1 - 1.5 * (k + .5) / 110; a = k * 2.399; q = math.sqrt(1 - h * h); bille(x + .41 * q * math.cos(a), .26 + .26 * q * math.sin(a), -.2 + .235 * h, .04, w[k % 2], (1.7, .9, .9), (0, 0, a))
        m = mat(c, .2, coat=.9, sss=.2); fil([(x - .5, .26, -.06), (x - .22, .26, .11), (x + .22, .26, .11), (x + .5, .26, -.06)], .16, m, rayons=[.8, 1.1, 1.1, .7])
        for d in (-.28, -.08, .12, .3): fil([(x + d - .04, .1, .19 - abs(d) * .25), (x + d + .05, .26, .28 - abs(d) * .3), (x + d - .03, .4, .22 - abs(d) * .25)], .018, mat('#ffe2d0', .4))
    for x, c in ((-.72, '#ff8a5c'), (-.05, '#7ccb45'), (.62, '#ff8a5c')):
        cyl(x, -.4, -.24, .29, .4, mat('#1f3a2e', .5, coat=.3)); cyl(x, -.4, -.03, .25, .05, w[0], bev=.02); [bille(x + .17 * math.cos(a), -.4 + .17 * math.sin(a), .0, .045, w[k % 2], (1.5, .9, .8), (0, 0, a)) for k, a in enumerate(np.linspace(0, TAU, 12, endpoint=False))]; cyl(x, -.4, .01, .11, .05, laque(c))
@f
def tacos():
    for k, (y, d) in enumerate(((.42, .16), (-.18, -.1))):
        P = [(.88 * math.cos(t), .88 * math.sin(t) * 1.02) for t in np.linspace(0, PI, 30)]; c = mat(('#f4bd52', '#ffcb63')[k], .6, coat=.15)
        plaque(P, .06, c, (d, y + .27, -.6), (-.24, 0, 0), .02); v = mat('#74c640', .45, coat=.3)
        for j in range(11): t = .22 + j * .27; x, z = .84 * math.cos(t), .84 * math.sin(t); bille(d + x, y + .02, -.55 + z, .16, v, (1.1, .9, .6), (j, .4 * j, j * 1.7))
        for j in range(14): t = .3 + j * .195; bille(d + .74 * math.cos(t), y - .02, -.54 + .76 * math.sin(t), .12, mat(('#7a3d22', '#94502c')[j % 2], .6), (1.2, 1, .9), (j, j, 0))
        for j, t in enumerate(np.linspace(.45, 2.75, 7)): bloc(d + .83 * math.cos(t), y - .1, -.55 + .87 * math.sin(t), .15, .15, .15, laque(('#ee3a2c', '#ffd23a')[j % 2]), .03, (.4, j, .5))
        plaque(P, .06, c, (d, y - .2, -.64), (.2, 0, 0), .02)
        for j in range(8): t = .35 + j * .35; q = .35 + .33 * ((j * 7 % 5) / 5); bille(d + q * math.cos(t), y - .26 + .2 * q * math.sin(t), -.62 + q * math.sin(t), .045, mat('#d8923a', .7), (1.2, .4, 1))
@f
def curry():
    bol('#2f9c95'); bille(0, 0, -.12, .92, mat('#e8961e', .15, coat=1), (1, 1, .2)); w = [mat(c, .4, coat=.3, sss=.15) for c in ('#ffffff', '#fff6e2')]; bille(-.42, .2, .0, .42, w[0], (1, 1, .7))
    for k in range(170): h = 1 - (k + .5) / 170; a = k * 2.399; q = math.sqrt(1 - h * h); bille(-.42 + .43 * q * math.cos(a), .2 + .43 * q * math.sin(a), .0 + .3 * h, .042, w[k % 2], (2, .9, .9), (R.uniform(-.5, .5), R.uniform(-.5, .5), a))
    for x, y in ((.25, -.3), (.52, .05), (.05, -.55), (.3, .4)): bloc(x, y, .09, .27, .24, .2, mat('#e0a35a', .5, coat=.7), .06, (.2, .2, x * 5))
    for x, y in ((-.25, -.42), (.5, -.35), (.15, .08), (.55, .33), (-.5, -.35)): bille(x, y, .1, .11, mat('#f3cf83', .45, coat=.6))
    for x, y in ((.02, -.2), (.38, -.1), (.0, .5)): cyl(x, y, .1, .11, .08, laque('#ff7a2a'), rot=(.3, .2, 0))
    for x, r in ((-.4, .4), (-.28, 1.9), (-.36, 3.2)): bille(x, .1, .34, .11, mat('#3fa544', .4), (1.6, .8, .3), (0, .2, r))
@f
def concarne():
    bol('#b8462e'); bille(0, 0, -.13, .92, mat('#8f2a14', .2, coat=.9), (1, 1, .28)); m = [mat(c, .55, coat=.5) for c in ('#7a3018', '#96401f', '#63240f')]
    pile(60, .8, -.02, m, lambda x, y, z, k: bille(x, y, z - .02, .1, k, (1.2, .9, .8), (x * 9, y * 9, 0)))
    pile(20, .74, .06, [mat('#b0202a', .15, coat=1)], lambda x, y, z, k: bille(x, y, z, .12, k, (1.5, .85, .8), (R.uniform(-.4, .4), .2, R.uniform(0, 3)))); pile(26, .78, .1, [laque('#ffd02e')], lambda x, y, z, k: bille(x + .05, y - .04, z, .06, k))
    w = mat('#ffffff', .35, coat=.5, sss=.2); tour(0, .02, .3, [(0, 0), (.3, 0), (.32, .06), (.2, .15), (.07, .24), (.03, .3), (0, .3)], w); [bille(.27 * math.cos(a), .02 + .27 * math.sin(a), .38, .05, mat('#4fae3f', .4), (1.4, .6, .4), (0, 0, a)) for a in (3.6, 4.4, 5.3, 6)]
@f
def falafel():
    assiette('#ffffff', '#2f9c95'); v = mat('#74c640', .45, coat=.3)
    for k in range(14): a = k * TAU / 14; bille(.68 * math.cos(a), .62 * math.sin(a), -.27, .24, v, (1.1, .8, .3), (.4 * math.sin(k * 2), .4, a))
    m = mat('#9c5f28', .85, coat=0); g = [mat(c, .85, coat=0) for c in ('#b87434', '#824a1e', '#c98a45')]
    for i, (x, y, z) in enumerate(((-.42, -.2, -.02), (.4, -.25, -.02), (0, .28, -.02), (0, -.12, .42))):
        bille(x, y, z, .33, m, (1, 1, .92))
        for k in range(90): h = 1 - 2 * (k + .5) / 90; a = k * 2.399 + i; q = math.sqrt(1 - h * h); r = .325; bille(x + r * q * math.cos(a), y + r * q * math.sin(a), z + r * h * .92, R.uniform(.03, .055), g[k % 3])
    cyl(.74, .22, -.12, .3, .24, laque('#ffffff'), .34); cyl(.74, .22, .0, .3, .03, mat('#f6e6bd', .4, coat=.6)); bille(.74, .2, .03, .05, laque('#ee3a2c'))
@f
def hotdog():
    p = mat('#dd9742', .4, coat=.5); [fondre([bille(x, y, z, .4, None, (1, .8, .85)) for x in np.linspace(-.75, .75, 9)], .035, 12, p) for y, z in ((.42, .02), (-.36, -.32))]
    s = mat('#c2452a', .15, coat=1); fil([(-1.12, 0, .08), (-.6, -.02, .1), (0, -.03, .11), (.6, -.02, .1), (1.12, 0, .08)], .25, s, rayons=[.8, 1, 1, 1, .8]); [bille(x, 0, .08, .2, s) for x in (-1.12, 1.12)]
    fil([(-.95 + k * .19, -.03 + .12 * (-1) ** k, .35) for k in range(11)], .055, laque('#ffd21e'))
@f
def poutine():
    bol('#e23b3b'); R.seed(5); j = [mat(c, .45, coat=.4, sss=.1) for c in ('#ffcf5e', '#f6b942', '#ffdb80')]
    for k in range(46): a = k * 2.399; h = (k + .5) / 46; q = .72 * math.sqrt(h); bloc(q * math.cos(a), q * math.sin(a), .0 + .42 * (1 - h), .62, .13, .13, j[k % 3], .025, (R.uniform(-.2, .2), R.uniform(-.45, .45), R.uniform(0, 3.1)))
    s = mat('#6d3514', .1, coat=1); fondre([bille(.42 * q * math.cos(a), .42 * q * math.sin(a), .42 - .16 * q, .22, s, (1.1, 1.1, .45)) for a, q in ((0, 0), (0, 1), (1.1, .9), (2.2, 1.1), (3.3, 1), (4.3, 1.3), (5.3, 1.1))] + [bille(x, y, z, .11, s, (.9, .9, 1.3)) for x, y, z in ((-.3, -.62, .16), (.35, -.6, .17), (.62, -.2, .15))], .025, 8, s)
    w = mat('#fffbe8', .4, coat=.5, sss=.2)
    for x, y, z in ((-.32, -.28, .47), (.08, -.4, .47), (.36, -.12, .5), (-.05, .02, .62), (-.45, .1, .42), (.25, .3, .48), (-.62, -.3, .2), (.58, -.42, .22)): bille(x, y, z, .14, w, (1.25, .95, .85), (x * 3, y * 3, x * 7))
@f
def banhmi():
    c = mat('#d98f3c', .45, coat=.35); a = lambda z, e: fondre([bille(x, 0, z, .42 * (1 - .32 * (abs(x) / 1.05) ** 3), None, (1, 1, e)) for x in np.linspace(-1.0, 1.0, 13)], .035, 10, c); a(-.38, .62); v = mat('#74c640', .45, coat=.3)
    for k in range(12): bille(-.95 + k * .172, -.32, -.1 + .03 * (-1) ** k, .15, v, (1, 1, .5), (.5, k, k))
    for k in range(7): bloc(-.8 + k * .265, -.34, .03, .27, .26, .07, mat(('#f29a86', '#a65a3a')[k % 2], .4, coat=.5), .03, (.1, .1 * (-1) ** k, 0))
    for k in range(18): x = -.88 + k * .104; fil([(x - .09, -.4, .12), (x, -.5, .16 + .03 * (k % 3)), (x + .1, -.44, .1)], .027, laque(('#ff8a2a', '#fffbee')[k % 2]))
    for x in (-.6, -.05, .5): bille(x, -.5, .16, .1, mat('#2f8f3c', .5), (1.5, .6, .5), (0, .4, x)); tore(x + .27, -.5, .13, .06, .025, laque('#ee2b2b'), (1.3, 0, 0))
    a(.3, .7)
    for x in (-.55, 0, .55): fil([(x - .16, -.24, .5), (x, -.02, .61), (x + .14, .2, .52)], .05, mat('#ffe2ac', .7))
@f
def couscous():
    bol('#3f6fd0'); m = [mat(c, .6, coat=.1, sss=.1) for c in ('#ffd98a', '#f6c866', '#ffe6ac')]; bille(0, 0, -.16, .92, m[1], (1, 1, .55)); pile(520, .9, .04, m, lambda x, y, z, k: bille(x + R.uniform(-.045, .045), y + R.uniform(-.045, .045), z + R.uniform(-.03, .04), R.uniform(.034, .05), k))
    for x, y, r, c in ((-.35, -.2, .3, '#ff7a2a'), (.3, -.38, -.4, '#ff7a2a'), (.02, .3, .1, '#7cbd4c'), (.42, .1, 1.0, '#7cbd4c')): fil([(x - .24 * math.cos(r), y - .24 * math.sin(r), .3), (x + .24 * math.cos(r), y + .24 * math.sin(r), .33)], .11, laque(c), rayons=[1.1, .75]); bille(x - .24 * math.cos(r), y - .24 * math.sin(r), .3, .12, laque(c)); bille(x + .24 * math.cos(r), y + .24 * math.sin(r), .33, .08, laque(c))
    for x, y in ((-.02, -.1), (.1, -.02), (-.6, .15), (.0, -.6), (.6, -.25), (-.2, .1)): bille(x, y, .42 - .32 * (x * x + y * y), .11, mat('#dc9a3c', .45, coat=.6))
@f
def salad():
    bol('#f4a259'); v = [mat(c, .45, coat=.35, sss=.1) for c in ('#7ccb45', '#5aae3a', '#a5dd62')]; R.seed(8); bille(0, 0, -.2, .9, v[1], (1, 1, .4))
    for k in range(40): a = k * 2.399; h = (k + .5) / 40; q = .85 * math.sqrt(h); o = bille(q * math.cos(a), q * math.sin(a), .02 + .34 * (1 - h), .26, v[k % 3], (1.2, .85, .16), (R.uniform(-.7, .7), R.uniform(-.7, .7), a)); d = o.modifiers.new('d', 'DISPLACE'); t = bpy.data.textures.new('t', 'CLOUDS'); t.noise_scale = .15; d.texture = t; d.strength = .12
    for x, y in ((-.4, -.3), (.35, -.4), (.1, .2), (.55, .1)): bille(x, y, .36, .17, laque('#f0322c'))
    for x, y, r in ((-.05, -.45, .3), (-.5, .12, -.3), (.2, -.1, .1)): cyl(x, y, .38, .2, .06, mat('#4f9e3a', .4), rot=(.5, r, 0)); cyl(x, y - .02, .4, .175, .06, mat('#e4f7bd', .3, coat=.6), rot=(.5, r, 0))
    for x, y in ((.05, .42), (-.25, .0)): tore(x, y, .45, .17, .025, laque('#b0447e'), (.4, .3, 0))
@f
def pancakes():
    assiette('#ffffff', '#5b8df6'); d = [mat('#c97b30', .55, coat=.2), mat('#ffdf9c', .7, sss=.15)]
    for k in range(4): x, y, z = .05 * math.sin(k * 2.2), .04 * math.cos(k * 3), -.32 + k * .2; cyl(x, y, z + .07, .78, .15, d[1], bev=.06); cyl(x, y, z + .12, .77, .1, d[0], bev=.045)
    s = mat('#a3480f', .05, coat=1, alpha=.92); fondre([bille(.0, 0, .43, .5, s, (1, 1, .1))] + [bille(q * math.cos(a), q * math.sin(a), .43, .14, s, (1.2, 1.2, .3)) for a, q in ((3.9, .6), (4.7, .66), (5.5, .6), (.6, .5), (2.4, .5))] + [bille(.8 * math.cos(a), .8 * math.sin(a), z, .085, s, (1, 1, 2)) for a, l in ((3.9, 0), (4.7, -.2), (5.5, .1)) for z in np.arange(l, .42, .08)], .02, 5, s)
    bloc(.03, -.02, .55, .34, .34, .15, mat('#ffe680', .2, coat=.8, sss=.2), .04, (0, 0, .5))
    for x, y, c in ((-.33, -.18, '#3a4fae'), (.36, -.24, '#e83050'), (-.2, .3, '#e83050')): bille(x, y, .54, .11, laque(c))
@f
def sprouts():
    m = [mat(c, .45, coat=.35, sss=.12) for c in ('#a9d86a', '#7fbf4a', '#93cc58')]; n = mat('#e4f5bd', .5)
    for i, (x, y, z, r) in enumerate(((-.5, -.1, -.35, .5), (.5, -.15, -.35, .48), (.02, .35, -.3, .5), (0, -.2, .35, .47))):
        bille(x, y, z, r * .94, m[0])
        for k in range(7): a = k * TAU / 7 + i; o = bille(x + .1 * r * math.cos(a), y + .1 * r * math.sin(a), z - .05 * (k % 3), r * .97, m[k % 3], (.96, .96, 1), (.15 * math.cos(a), .15 * math.sin(a), a)); d = o.modifiers.new('d', 'DISPLACE'); t = bpy.data.textures.new('t', 'CLOUDS'); t.noise_scale = .3; d.texture = t; d.strength = .09; d.texture_coords = 'GLOBAL'
        for a in (-.7, 0, .7): fil([(x + .1 * math.sin(a), y - r * .75, z - r * .72), (x + r * .55 * math.sin(a), y - r * 1.0, z - .05), (x + r * .75 * math.sin(a), y - r * .72, z + r * .62)], .018, n, rayons=[1.5, 1, .3])
@f
def peas():
    v = mat('#5fb53a', .4, coat=.5); c = mat('#8fd658', .4, coat=.4)
    for y, z, r in ((.42, .32, .12), (-.2, -.2, -.1)):
        P = [(1.15 * math.cos(t), .34 * math.sin(t) * (1 if math.sin(t) < 0 else .75) + .1 * math.cos(t) ** 2) for t in np.linspace(0, TAU, 40, endpoint=False)]; plaque([(p * 1.02, q * 1.12) for p, q in P], .14, v, (0, y + .08, z), (-.35, r, 0), .06); plaque([(p * .93, q * .86) for p, q in P], .16, c, (0, y + .02, z), (-.35, r, 0), .04)
        for k in range(6): x = -.72 + k * .288; bille(x * math.cos(r), y - .1, z + .02 - x * math.sin(r), .165 - .02 * abs(k - 2.5) / 2.5, laque('#7ccb45'))
        fil([(1.1 * math.cos(r), y + .05, z + .08 - 1.1 * math.sin(r)), (1.25, y, z + .2 - 1.2 * math.sin(r)), (1.3, y, z + .36 - 1.2 * math.sin(r))], .04, v)
    for x, y in ((-.7, -.75), (.55, -.8), (.85, -.62)): bille(x, y, -.5, .16, laque('#7ccb45'))
@f
def sweetpotato():
    m = mat('#c4583a', .65, coat=.15); o = fondre([bille(x, .25, z, r, None) for x, z, r in ((-.95, .0, .16), (-.65, .08, .42), (-.2, .14, .56), (.3, .12, .54), (.7, .04, .36), (1.0, -.05, .13))], .035, 14, m)
    for x, z in ((-.5, .25), (.1, .35), (.5, .1), (-.15, -.1)): p, n = sur_face(o, x, z); fil([(p[0] - .09, p[1], p[2]), (p[0], p[1] - .01, p[2] + .015), (p[0] + .09, p[1], p[2])], .014, mat('#8f3a26', .7))
    for x, y, r in ((-.42, -.55, .1), (.12, -.62, -.15), (.62, -.5, .2)): cyl(x, y, -.32, .36, .13, m, rot=(1.0, r, 0)); cyl(x, y - .03, -.31, .325, .14, mat('#ff9a3a', .4, coat=.6, sss=.15), rot=(1.0, r, 0)); cyl(x, y - .045, -.302, .2, .14, mat('#ffb45e', .4, coat=.6), rot=(1.0, r, 0))
@f
def artichoke():
    m = [mat(c, .5, coat=.3, sss=.1) for c in ('#7fae52', '#92c062', '#6d9c4a')]; p = mat('#a184b8', .5); bille(0, 0, .0, .6, m[2], (1, 1, 1.1))
    for j in range(7):
        z = -.5 + j * .19; r = .66 * math.sqrt(max(.04, 1 - ((z + .05) / .95) ** 2)); n = 9 if j < 5 else 6
        for i in range(n): a = i * TAU / n + j * .35; h = .42 - j * .012; e = .55 - j * .02; bille(r * math.cos(a), r * math.sin(a), z, .3, m[(i + j) % 3], (.3, .82, 1.15), (0, .38 - j * .1, a)); bille((r + .13 - j * .025) * math.cos(a), (r + .13 - j * .025) * math.sin(a), z + .3, .05, p, (.6, 1, 1.5), (0, .38 - j * .1, a))
    cyl(0, 0, -.85, .16, .5, m[1], .14, .04)
@f
def pear():
    m = mat('#c9d64a', .28, coat=.7, sss=.12); tour(0, 0, -.95, [(0, .06), (.2, 0), (.5, .08), (.75, .38), (.76, .7), (.58, 1.08), (.38, 1.4), (.32, 1.62), (.2, 1.8), (0, 1.84)], m); R.seed(6)
    for k in range(26): a = R.uniform(-PI, 0); z = R.uniform(-.7, .1); bille(.745 * math.cos(a), .745 * math.sin(a), z, .014, mat('#97a02c', .6))
    fil([(0, 0, .82), (.03, 0, 1.0), (.12, 0, 1.18)], .045, mat('#6b4123', .7)); bille(.38, 0, 1.06, .3, mat('#5cb345', .4), (1.15, .5, .2), (0, -.35, 0))
@f
def cherries():
    r = laque('#d3122e'); v = mat('#5f8f35', .5)
    for x, y, z in ((-.45, 0, -.4), (.48, -.1, -.48)): tour(x, y, z - .45, [(0, .04), (.2, 0), (.42, .22), (.47, .48), (.36, .76), (.14, .82), (0, .74)], r); fil([(x, y, z + .3), (x * .75, y, z + .85), (.12, 0, 1.0)], .032, v)
    fil([(.08, 0, 1.0), (.18, 0, 1.03)], .06, mat('#6b4123', .7)); bille(.5, 0, .95, .38, mat('#58b043', .4, coat=.4), (1.15, .5, .18), (0, .3, 0)); fil([(.15, -.05, 1.02), (.5, -.12, .98), (.85, -.05, .82)], .014, mat('#a5dd62', .5))
@f
def pineapple():
    m = [mat(c, .45, coat=.4) for c in ('#f5b52e', '#e9a01f', '#ffc94a')]; bille(0, 0, -.35, .58, m[1], (1, 1, 1.25))
    for j in range(9):
        z = -.98 + j * .155; r = .6 * math.sqrt(max(.05, 1 - ((z + .35) / .76) ** 2)); n = 13
        for i in range(n): a = (i + .5 * (j % 2)) * TAU / n; bille(r * math.cos(a), r * math.sin(a), z, .13 * (.6 + .4 * r / .6), m[(i + j) % 3], (.8, 1, .95), (0, 0, a)); bille((r + .1) * math.cos(a), (r + .1) * math.sin(a), z + .02, .026, mat('#8a5a1c', .6))
    v = [mat(c, .45, coat=.3) for c in ('#4f9e3a', '#6cb84a', '#3f8a34')]
    for j, (n, h, e) in enumerate(((8, .5, .55), (7, .72, .36), (5, .92, .16))):
        for i in range(n): a = i * TAU / n + j * .5; fil([(.1 * math.cos(a), .1 * math.sin(a), .32), ((.12 + e * .5) * math.cos(a), (.12 + e * .5) * math.sin(a), .32 + h * .65), ((.1 + e * 1.15) * math.cos(a), (.1 + e * 1.15) * math.sin(a), .32 + h)], .1, v[(i + j) % 3], rayons=[1, .8, .08])
@f
def strawberries():
    m = laque('#ee2438'); g = mat('#ffe27a', .4); v = mat('#4fa83c', .45, coat=.3)
    for x, y, z, s, b in ((-.46, .05, -.12, 1.0, -.15), (.5, -.2, -.3, .8, .25)):
        pr = [(0, 0), (.16, .03), (.4, .3), (.56, .68), (.54, .92), (.36, 1.08), (0, 1.1)]; tour(x, y, z - .6 * s, [(p * s, q * s) for p, q in pr], m, rot=(0, b, 0)); ax = Vector((math.sin(b), 0, math.cos(b))); ex = Vector((math.cos(b), 0, -math.sin(b)))
        for j, q in enumerate((.22, .4, .58, .76, .93)):
            r = float(np.interp(q, [p[1] for p in pr], [p[0] for p in pr])); n = 5 + j * 2
            for i in range(n): a = (i + .5 * (j % 2)) * TAU / n; p = Vector((x, y, z - .6 * s)) + ax * q * s + ex * (r * s * 1.0 * math.cos(a)) + Vector((0, 1, 0)) * (r * s * 1.0 * math.sin(a)); bille(*p, .032 * s, g, (.8, .8, 1.4))
        t = Vector((x, y, z - .6 * s)) + ax * 1.1 * s
        for i in range(7): a = i * TAU / 7; d = ex * math.cos(a) + Vector((0, 1, 0)) * math.sin(a); fil([t, t + d * .24 * s + ax * .06, t + d * .46 * s - ax * .06], .085 * s, v, rayons=[.8, 1, .15])
        fil([t, t + ax * .14, t + ax * .25 + ex * .06], .04, v)
@f
def chocolate():
    c = mat('#5d2f1a', .22, coat=.8); e = mat('#6b3820', .2, coat=.8); r = (-.95, .16, 0); M = Matrix.Rotation(.16, 4, 'Y') @ Matrix.Rotation(-.95 + PI / 2, 4, 'X')
    def pos(x, y, z): return M @ Vector((x, y, z))
    q = M.to_euler(); o = bloc(*pos(0, 0, 0), 1.35, 1.95, .16, c, .03, q)
    for i in range(3):
        for j in range(4): bloc(*pos(-.43 + i * .43, -.7 + j * .47, .11), .37, .4, .12, e, .05, q)
    bloc(*pos(0, -.55, .02), 1.46, 1.0, .33, mat('#e23a4e', .4, coat=.4), .03, q); bloc(*pos(0, .0, .02), 1.42, .24, .28, mat('#e9edf5', .22, .85), .03, q); bloc(*pos(0, -.6, .03), 1.2, .3, .335, mat('#ffd23a', .4, coat=.4), .02, q)
@f
def donut():
    p = mat('#d9973f', .55, coat=.2); tore(0, 0, -.1, .62, .37, p, e=(1, 1, .9)); g = mat('#ff86b8', .15, coat=1, sss=.15)
    fondre([bille((.62 + .02 * math.sin(k * 3)) * math.cos(k * TAU / 40), (.62 + .02 * math.sin(k * 3)) * math.sin(k * TAU / 40), .06, .335 + .025 * math.sin(k * 1.7), None, (1, 1, .82)) for k in range(40)], .03, 8, g); R.seed(12); k = 0
    for i in range(80):
        a = i * 2.399; q = .62 + R.uniform(-.24, .24); z = .06 + .285 * math.sqrt(max(0, 1 - ((q - .62) / .34) ** 2)) + .01; x, y = q * math.cos(a), q * math.sin(a); d = R.uniform(0, PI); fil([(x - .05 * math.cos(d), y - .05 * math.sin(d), z), (x + .05 * math.cos(d), y + .05 * math.sin(d), z)], .022, laque(('#ffffff', '#ffd21e', '#4fc3f7', '#7ccb45', '#ff5a3c')[i % 5]))
@f
def coffee():
    b = laque('#4f8fe8'); tour(-.12, 0, -.75, [(0, 0), (.42, 0), (.5, .05), (.68, .7), (.72, 1.15), (.76, 1.2), (.7, 1.2), (.64, .75), (0, .7)], b); tore(.68, 0, -.08, .27, .085, b, (PI / 2, 0, 0), (1, 1.15, 1)); cyl(-.12, 0, .3, .69, .05, mat('#5a2e14', .1, coat=1)); tore(-.12, 0, .32, .6, .05, mat('#c98f55', .4, coat=.5), e=(1, 1, .4)); cyl(0, 0, -.8, 1.05, .07, laque('#ffffff'), 1.12, .03)
    for k, x in enumerate((-.38, -.08, .2)): fil([(x, 0, .55), (x + .09, 0, .75), (x - .05, 0, .95), (x + .06, 0, 1.15 + .08 * (k == 1))], .035, mat('#ffffff', .5, emi=.3, alpha=.75), rayons=[.4, 1, 1, .2])
    for x, y, r in ((.62, -.72, .4), (.86, -.5, 1.4)): bille(x, y, -.66, .12, mat('#4a2412', .35, coat=.6), (1.35, .9, .7), (0, 0, r)); fil([(x - .13 * math.cos(r), y - .13 * math.sin(r), -.585), (x + .13 * math.cos(r), y + .13 * math.sin(r), -.585)], .014, mat('#2a130a', .5))
@f
def ramen():
    bol('#d8362e'); tore(0, 0, .06, 1.0, .035, laque('#ffffff')); bille(0, 0, -.1, .92, mat('#c97f2c', .08, coat=1), (1, 1, .2)); n = [mat(c, .35, coat=.5, sss=.15) for c in ('#ffe08a', '#f9d06a')]
    for k in range(20): y = -.62 + k * .055; fil([(-.6 + .03 * (k % 3), y, .05), (-.3, y + .07, .17), (0, y - .05, .12), (.3, y + .06, .17), (.5, y, .05)], .034, n[k % 2])
    for x, y in ((-.42, -.32), (-.1, -.5)): bille(x, y, .2, .22, mat('#fffaf0', .3, coat=.6, sss=.2), (.95, 1.15, .5), (.3, 0, x)); bille(x, y - .02, .27, .13, laque('#ff9a1f'), (1, 1.1, .5), (.3, 0, x))
    for x, y in ((.42, -.32), (.55, -.02)): cyl(x, y, .2, .27, .08, mat('#b8694c', .45, coat=.5), rot=(.25, .2, 0)); tore(x, y - .01, .235, .16, .035, mat('#f3c9a8', .4), (.25, .2, 0), (1, 1, .5))
    for d in (0, .3): plaque([(-.24, 0), (.24, 0), (.24, .62), (-.24, .62)], .03, mat('#1f3a2a', .5), (.05 + d, .62 - d * .3, .05), (-.15, .12, -.1), .01)
    for x, y in ((-.55, .1), (-.35, .28), (-.2, .05), (.05, -.1), (.15, .2), (-.62, -.08)): tore(x, y, .22, .06, .022, mat('#5fbf45', .4))
@f
def carrot():
    c = mat('#ff8426', .35, coat=.6, sss=.12); v = [mat(k, .45, coat=.3) for k in ('#4fa83c', '#6cc04a')]
    for x, y, a, s in ((-.3, .15, .35, 1), (.38, -.2, -.25, .85)):
        d = Vector((math.sin(a), 0, -math.cos(a))); o = Vector((x - d.x * .45, y, .4 - d.z * 0)); fil([o + d * t * s for t in (0, .15, .6, 1.1, 1.45)], .27 * s, c, rayons=[.75, 1, .8, .45, .06])
        for k, t in enumerate((.25, .45, .7, .95)): p = o + d * t * s; r = .27 * s * (1.02 - t * .5); fil([p + Vector((q, -math.sqrt(max(0, r * r - q * q)) - .004, 0)) for q in np.linspace(-r * .7, r * (.1 + .15 * (k % 2)), 5)], .012, mat('#c95a10', .6))
        for k in range(7): b = (k - 3) * .2; e = Vector((math.sin(-a + b), .12 * math.sin(k * 2), math.cos(-a + b))); fil([o - d * .1, o + e * .4 * s, o + e * (.72 + .1 * (k % 2)) * s], .06, v[k % 2], rayons=[.6, 1, .3]); [bille(*(o + e * (.45 + .12 * j) * s), .085 * s, v[(k + j) % 2], (1, .6, 1)) for j in range(3)]
@f
def beetroot():
    m = mat('#8c1a4e', .3, coat=.6); tour(-.28, .1, -.75, [(0, -.35), (.03, -.2), (.12, .02), (.5, .25), (.66, .62), (.5, 1.0), (.15, 1.16), (0, 1.16)], m); t = mat('#c22a68', .4, coat=.5); v = mat('#4fa83c', .45, coat=.35)
    for a, h in ((-.6, .6), (-.12, .68), (.4, .6)): p = Vector((-.28, .1, .38)); q = p + Vector((math.sin(a) * h * .6, 0, math.cos(a) * h * .6)); e = p + Vector((math.sin(a * 1.3) * h, 0, math.cos(a * 1.3) * h)); fil([p, q, e], .05, t); bille(*((q + e) / 2 + Vector((0, .02, .03))), .24, v, (.62, .2, 1.05), (0, a * 1.2, 0)); fil([q + Vector((0, -.07, 0)), e + Vector((0, -.05, .05))], .022, t)
    for k, r in enumerate((.42, .33, .235, .14, .05)): cyl(.55, -.55 - k * .006, -.52, r, .16, mat(('#7a1543', '#b52460', '#d6457f', '#a81f58', '#e0659a')[k], .3, coat=.7), bev=.02, rot=(1.15, .2, 0))
@f
def tofu():
    w = mat('#fff6e2', .5, coat=.25, sss=.25); cyl(0, 0, -.62, 1.15, .1, laque('#3f7bd8'), 1.2, .03)
    for x, y, z, r in ((-.42, .1, -.3, .2), (.42, .0, -.3, -.25), (-.02, .05, .22, .5)): bloc(x, y, z, .74, .74, .5, w, .06, (0, 0, r))
    for k in range(14): a = k * 2.4; tore(.2 * math.sqrt(k / 14) * 1.6 * math.cos(a), .05 + .2 * math.sqrt(k / 14) * 1.5 * math.sin(a), .485, .05, .02, mat('#5fbf45', .4))
    s = mat('#5a2810', .06, coat=1); fondre([bille(.4 + .16 * math.cos(a), -.32 + .02 * math.sin(a), -.04, .09, s, (1, 1, .4)) for a in np.linspace(0, TAU, 7)] + [bille(.38, -.43, z, .06, s) for z in np.arange(-.4, -.02, .06)], .02, 6, s)
@f
def grapes():
    m = [mat(c, .15, coat=1, sss=.2) for c in ('#6a2c91', '#7d3aa8', '#59237c')]; R.seed(2)
    for j, (z, n, r) in enumerate(((.42, 6, .5), (.18, 8, .56), (-.08, 7, .5), (-.34, 6, .4), (-.58, 4, .27), (-.8, 2, .12), (-1.0, 1, 0))):
        for i in range(n): a = i * TAU / n + j * .6; bille(r * math.cos(a), r * math.sin(a), z + R.uniform(-.03, .03), .215, m[(i + j) % 3])
    bille(0, 0, 0, .42, m[2], (1, 1, 1.3)); b = mat('#7a5a2c', .7); fil([(0, 0, .5), (.02, 0, .85), (.14, 0, 1.08)], .05, b); v = mat('#6cc04a', .45, coat=.3); bille(-.36, -.05, .82, .36, v, (1, .25, .75), (0, .3, 0)); bille(-.6, -.05, .68, .22, v, (1, .25, .8), (0, -.2, 0)); bille(-.3, -.05, .62, .2, v, (.8, .25, 1)); fil([(.05, 0, .85), (.35, -.1, .9), (.45, -.1, .72), (.58, -.1, .82)], .02, v)
@f
def kiwi():
    p = mat('#8a6236', .95, coat=0); o = bille(-.42, .3, .05, .66, p, (1.2, .95, .95), (0, -.3, .2))
    r = (1.25, 0, .18); M = Euler(r).to_matrix(); c = Vector((.4, -.35, -.2))
    def au(x, y, z): return c + M @ Vector((x, y, z))
    cyl(*c, .66, .3, p, .62, .08, r); cyl(*au(0, 0, .15), .61, .04, mat('#8fce3a', .25, coat=.8, sss=.2), bev=.015, rot=r); cyl(*au(0, 0, .165), .4, .04, mat('#a9de58', .25, coat=.8, sss=.2), bev=.015, rot=r); q = au(0, 0, .185); bille(*q, .19, mat('#f6f8cf', .4, coat=.5), (1, 1, .16), r)
    for k in range(30): a = k * TAU / 30; e = .29 + .055 * (k % 3); bille(*au(e * math.cos(a), e * math.sin(a), .19), .028, laque('#1d1712'), (1.7, .9, .6), Euler((0, 0, a)).to_matrix().to_4x4().to_euler() if False else (r[0], r[1], r[2]))
@f
def orange():
    m = mat('#ff8f1a', .45, coat=.5); o = bille(-.35, .3, .1, .72, m); d = o.modifiers.new('d', 'DISPLACE'); t = bpy.data.textures.new('t', 'STUCCI'); t.noise_scale = .05; d.texture = t; d.strength = .018; bille(-.35, .25, .82, .05, mat('#5f8f35', .6)); bille(-.08, .25, .95, .28, mat('#4fa83c', .4, coat=.4), (1.15, .5, .2), (0, -.35, 0))
    r = (1.25, 0, .15); M = Euler(r).to_matrix(); c = Vector((.45, -.4, -.25))
    def au(x, y, z): return c + M @ Vector((x, y, z))
    cyl(*c, .62, .26, m, .6, .08, r); cyl(*au(0, 0, .12), .575, .05, mat('#fff0cf', .5), bev=.015, rot=r)
    for k in range(9): a = k * TAU / 9; plaque([(.07 * math.cos(a) + q * math.cos(a + e), .07 * math.sin(a) + q * math.sin(a + e)) for q, e in ((.02, 0), (.3, -.27), (.42, -.27), (.455, -.12), (.455, .12), (.42, .27), (.3, .27))], .05, mat('#ffa52e', .15, coat=1, sss=.25), au(0, 0, .15), (r[0] - PI / 2, 0, r[2]), .018)
@f
def hummus():
    bol('#2f9c95'); h = mat('#eccb8c', .5, coat=.3, sss=.15); bille(0, 0, -.12, .92, h, (1, 1, .3))
    for k in range(3): r = .7 - k * .2; fil([(r * math.cos(a) * (1 - .03 * a), r * math.sin(a) * (1 - .03 * a), .1 + .05 * k) for a in np.linspace(0, TAU * .97, 30)], .085, h)
    s = mat('#d99a1a', .04, coat=1, alpha=.9); fil([(.58 * math.cos(a), .58 * math.sin(a), .16) for a in np.linspace(.4, 5.6, 24)], .045, s); [bille(x, y, .3, .115, mat('#dfae5c', .45, coat=.6)) for x, y in ((-.1, .02), (.1, .06), (0, -.13))]
    R.seed(7); [bille(q * math.cos(a), q * math.sin(a), .2, .022, mat('#c9341e', .6)) for q, a in ((R.uniform(.15, .7), R.uniform(0, TAU)) for _ in range(34))]; [bille(x, y, .33, .07, mat('#3fa544', .4), (1.6, .8, .3), (0, .2, z)) for x, y, z in ((.18, -.1, .5), (-.18, .1, 2.2))]
    for x, a in ((.62, -.15), (.86, .15)): plaque([(-.3, 0), (.3, 0), (0, .62)], .08, mat('#e8b264', .65), (x, .35, .08), (-.25, a, -.3), .03)
@f
def dumplings():
    cyl(0, 0, -.5, 1.12, .36, mat('#d9a35c', .6, coat=.15), bev=.04); [tore(0, 0, z, 1.12, .045, mat('#b87a38', .6)) for z in (-.62, -.38)]; cyl(0, 0, -.31, 1.03, .03, mat('#c08a48', .7)); w = mat('#fff4e0', .3, coat=.6, sss=.3)
    for i, (x, y) in enumerate(((-.5, .3), (.5, .3), (0, -.45), (-.72, -.38), (.72, -.38))):
        r = .4 if i < 3 else .34; bille(x, y, -.1, r, w, (1, 1, .78))
        for k in range(11): a = k * TAU / 11 + i; fil([(x + r * .86 * math.cos(a), y + r * .86 * math.sin(a), -.02), (x + r * .5 * math.cos(a + .25), y + r * .5 * math.sin(a + .25), .17), (x + r * .1 * math.cos(a + .6), y + r * .1 * math.sin(a + .6), .27)], .05, w, rayons=[.5, 1, .9])
        bille(x, y, .28, .07, w)
@f
def croissant():
    m = [mat(c, .35, coat=.6) for c in ('#d98a35', '#c97a28', '#e39c48')]; P = lambda t: Vector((1.0 * math.sin(t), -.1 + .15 * abs(math.sin(t)), -.55 + .75 * math.cos(t)))
    for k in range(9):
        t = -1.5 + k * .375; e = 1 - (abs(k - 4) / 4.6) ** 1.6; p = P(t); bille(*p, .46 * (.42 + .58 * e), m[k % 3], (.85, .95, 1), (0, t, 0)); [fil([p + Vector((0, -.46 * (.3 + .7 * e) * .93 * math.cos(b), 0)) + Vector((math.sin(t), 0, math.cos(t))) * .46 * (.3 + .7 * e) * math.sin(b) + Vector((math.cos(t), 0, -math.sin(t))) * .08 * j * e for b in np.linspace(-1.1, 1.1, 7)], .014, mat('#a55f1c', .6)) for j in (-1, 1)]
@f
def milkshake():
    v = mat('#dff4ff', .03, coat=1, alpha=.28); tour(0, 0, -1.1, [(0, 0), (.42, 0), (.44, .05), (.12, .14), (.12, .22), (.3, .32), (.55, 1.5), (.58, 1.54), (.53, 1.5), (.28, .36), (0, .34)], v); tour(0, 0, -.74, [(0, 0), (.26, .02), (.5, 1.1), (0, 1.12)], mat('#ff9cc4', .35, coat=.6, sss=.2)); w = mat('#ffffff', .45, coat=.3, sss=.25)
    for z, r, n in ((.46, .36, 9), (.64, .25, 7), (.8, .13, 5)): [bille(r * math.cos(a), r * math.sin(a), z, .17, w) for a in np.linspace(0, TAU, n, endpoint=False)]
    bille(0, 0, .6, .33, w); bille(0, 0, .92, .13, w); bille(.0, -.04, 1.07, .13, laque('#e8203f')); fil([(0, -.04, 1.17), (.08, -.04, 1.32), (.2, -.04, 1.38)], .016, mat('#5f8f35', .5)); fil([(.18, .1, .4), (.38, .1, 1.05), (.5, .1, 1.42)], .055, laque('#4fc3f7')); R.seed(3)
    for k in range(22): a = R.uniform(-PI, 0); q = R.uniform(.3, .5); bille(q * math.cos(a), q * math.sin(a), .56 + .3 * (.5 - q), .025, laque(('#ff5a3c', '#ffd21e', '#4fc3f7', '#7ccb45')[k % 4]))
@f
def kombucha():
    v = mat('#ffe2b0', .03, coat=1, alpha=.3); P = [(0, 0), (.42, 0), (.46, .05), (.46, 1.0), (.42, 1.15), (.2, 1.42), (.17, 1.5), (.17, 1.75), (0, 1.75)]; tour(0, 0, -1.05, P, v); tour(0, 0, -1.0, [(0, 0), (.41, 0), (.42, 1.0), (.38, 1.1), (.15, 1.36), (0, 1.36)], mat('#e0852a', .1, coat=1, alpha=.88)); cyl(0, 0, .76, .2, .16, laque('#ffffff')); tore(0, 0, .6, .19, .025, mat('#c2c9d6', .2, .9))
    tour(0, 0, -.8, [(.468, 0), (.472, .02), (.472, .6), (.468, .62)], mat('#fff6e2', .5)); plaque(feuille(.24) if 'feuille' in globals() else fleur(.2, 5), .03, laque('#4fa83c'), (0, -.48, -.5), (0, 0, 0), .01); R.seed(5)
    for k in range(26): a = R.uniform(-PI, 0); z = R.uniform(-.16, .1) if k % 2 else R.uniform(-1, -.84); bille(.43 * math.cos(a), .43 * math.sin(a), z, R.uniform(.016, .035), mat('#fff6dc', .1, coat=1, emi=.4))
@f
def honey():
    tour(0, 0, -.95, [(0, 0), (.5, 0), (.62, .1), (.68, .5), (.62, .95), (.48, 1.1), (.48, 1.2), (0, 1.2)], mat('#ffab1a', .06, coat=1, sss=.35, emi=.12)); tour(0, 0, -.97, [(0, 0), (.53, 0), (.65, .1), (.71, .5), (.65, .97), (.51, 1.13), (.51, 1.26), (.54, 1.28)], mat('#fff1cf', .03, coat=1, alpha=.18)); tour(0, 0, -.62, [(.7, 0), (.725, .02), (.72, .34), (.695, .36)], mat('#fff6e2', .5)); plaque([(.15 * math.sin(k * PI / 3), .15 * math.cos(k * PI / 3)) for k in range(6)], .03, laque('#ff9a1f'), (0, -.73, -.45), (0, 0, 0), .01)
    b = mat('#b8763a', .55, coat=.2); fil([(.1, 0, .2), (.75, 0, 1.25)], .05, b); d = Vector((.53, 0, .85)).normalized(); [cyl(*(Vector((.1, 0, .2)) + d * (k * .1)), .15 + .05 * math.sin(k * .8 + .3), .06, b, bev=.02, rot=(0, math.atan2(d.x, d.z), 0)) for k in range(5)]; h = mat('#ffb52e', .05, coat=1, sss=.3); fondre([bille(*(Vector((.1, 0, .2)) + d * (k * .1)), .15, h) for k in range(4)] + [bille(.1, -.04, z, .1, h) for z in np.arange(.1, .3, .05)], .025, 6, h)
@f
def cucumber():
    v = mat('#2f8a3c', .35, coat=.6); fil([(-1.05, .3, -.35), (-.4, .3, .1), (.35, .3, .4), (.95, .3, .5)], .36, v, rayons=[.55, 1, 1, .6]); w = mat('#6fbf5a', .4, coat=.5)
    [fil([(-.8 + k * .5, .3 - .36 * math.cos(b), -.12 + k * .2 + .3 * math.sin(b)), (-.45 + k * .5, .3 - .36 * math.cos(b), .07 + k * .17 + .3 * math.sin(b))], .018, w) for k in range(3) for b in (-.4, .3)]
    for x, z, a in ((-.45, -.62, .1), (.3, -.55, -.1), (.92, -.38, -.3)):
        r = (1.3, 0, a); M = Euler(r).to_matrix(); c = Vector((x, -.45, z)); cyl(*c, .37, .13, v, bev=.03, rot=r); q = c + M @ Vector((0, 0, .055)); cyl(*q, .335, .05, mat('#d8f2a6', .3, coat=.6, sss=.3), bev=.01, rot=r)
        for k in range(9): t = k * TAU / 9; bille(*(c + M @ Vector((.17 * math.cos(t), .17 * math.sin(t), .088))), .035, mat('#f7fbdc', .3, coat=.8), (1.5, .8, .4), (r[0], r[1], r[2]))
@f
def tomato():
    m = mat('#e8311f', .15, coat=1, sss=.15); fondre([bille(-.3 + .3 * math.cos(a), .2 + .3 * math.sin(a), 0, .55, m, (1, 1, .95)) for a in np.linspace(0, TAU, 6)[:-1]], .03, 9, m); v = mat('#3f9b3a', .45, coat=.3)
    for k in range(5): a = k * TAU / 5 + .3; fil([(-.3, .2, .54), (-.3 + .25 * math.cos(a), .2 + .25 * math.sin(a), .6), (-.3 + .5 * math.cos(a), .2 + .5 * math.sin(a), .5)], .06, v, rayons=[1, 1, .2])
    fil([(-.3, .2, .5), (-.26, .2, .82)], .05, v)
    r = (1.3, 0, .15); M = Euler(r).to_matrix(); c = Vector((.5, -.5, -.3)); cyl(*c, .52, .2, m, bev=.06, rot=r); cyl(*(c + M @ Vector((0, 0, .09))), .47, .05, mat('#ff8a6b', .25, coat=.8, sss=.2), bev=.015, rot=r)
    for k in range(5): a = k * TAU / 5; bille(*(c + M @ Vector((.27 * math.cos(a), .27 * math.sin(a), .11))), .15, mat('#d9341f', .1, coat=1), (1, .8, .16), r); [bille(*(c + M @ Vector((q * math.cos(a + e), q * math.sin(a + e), .135))), .026, mat('#ffe2a0', .4)) for q, e in ((.22, .2), (.32, -.15), (.34, .2))]
@f
def bellpepper():
    m = mat('#ffc21a', .15, coat=1, sss=.12); fondre([bille(.36 * math.cos(a), .32 * math.sin(a), z, r, m, (1, 1, 1.35)) for a in (.5, 2.07, 3.64, 5.2) for z, r in ((.1, .46), (-.42, .37))], .03, 10, m); v = mat('#3f9b3a', .45, coat=.4)
    cyl(0, 0, .66, .22, .1, v, .13, .03); fil([(0, 0, .66), (.03, 0, .95), (.16, 0, 1.12)], .075, v)
@f
def pumpkin():
    m = mat('#f58220', .4, coat=.6, sss=.1)
    for k in range(10): a = k * TAU / 10 + .15; bille(.52 * math.cos(a), .52 * math.sin(a), -.15, .52, m, (.95, .95, 1.15))
    v = mat('#7a8a35', .6); fil([(0, 0, .3), (.02, 0, .62), (.2, 0, .85)], .12, v, rayons=[1.3, .9, .8]); g = mat('#4fa83c', .45, coat=.3); bille(-.45, -.25, .55, .3, g, (1.1, .8, .22), (.3, -.3, 0)); fil([(.05, 0, .55), (.4, -.2, .7), (.55, -.3, .55), (.68, -.35, .68)], .025, g)
@f
def peach():
    m = mat('#ff9f6b', .65, coat=.1, sss=.3); bille(-.13, .1, 0, .76, m, (.9, .95, 1)); bille(.13, .1, 0, .76, mat('#ff7d5e', .65, coat=.1, sss=.3), (.9, .95, 1)); fil([(0, .1, .72), (.02, .1, .95)], .045, mat('#7a5a2c', .7)); v = mat('#5cb043', .4, coat=.4); bille(.34, .05, .92, .32, v, (1.2, .5, .16), (0, -.3, 0))
    r = (1.25, 0, .2); M = Euler(r).to_matrix(); c = Vector((.62, -.6, -.42)); bille(*c, .46, m, (1, 1, .7), r); cyl(*(c + M @ Vector((0, 0, .1))), .44, .24, mat('#ffcf6b', .25, coat=.7, sss=.3), bev=.05, rot=r); bille(*(c + M @ Vector((0, 0, .22))), .17, mat('#8a4a25', .7), (.8, 1.15, .6), r)
@f
def blueberries():
    R.seed(6); m = [mat(c, .5, coat=.35) for c in ('#3f57a8', '#4b66bd', '#34488f')]
    for k, (x, y, z) in enumerate(((-.55, .2, -.4), (.05, .3, -.42), (.62, .2, -.4), (-.28, -.35, -.45), (.34, -.35, -.44), (-.25, .1, .12), (.33, .1, .13), (.03, 0, .6))):
        bille(x, y, z, .34, m[k % 3]); a = R.uniform(-.5, .5); n = Vector((math.sin(a), -.75, .6)).normalized(); q = n.to_track_quat('Z', 'Y').to_euler(); p = Vector((x, y, z)) + n * .325; tore(*p, .1, .032, m[2], q); bille(*p, .07, mat('#1f2c5e', .7), (1, 1, .3), q)
    [bille(x, -.3, z, .24, mat('#5cb043', .4, coat=.4), (1.3, .5, .25), (0, a, 0)) for x, z, a in ((-.42, .72, .5), (-.75, .1, -.3))]
@f
def papaya():
    p = mat('#f0a62c', .4, coat=.4); r = (0, .35, 0); bille(-.3, .35, .05, .62, p, (.9, .9, 1.45), r); bille(-.62, .35, .55, .34, mat('#8fae3a', .45, coat=.3), (.9, .9, 1), r)
    bille(.38, -.2, -.1, .6, p, (.95, .55, 1.5), (0, .2, 0)); o = bille(.38, -.42, -.1, .56, mat('#ff7a3d', .25, coat=.7, sss=.25), (.88, .3, 1.42), (0, .2, 0)); bille(.4, -.56, -.12, .3, mat('#ffb07a', .4, coat=.5), (.7, .22, 1.6), (0, .2, 0)); n = mat('#1f1a22', .12, coat=1); R.seed(3)
    for k in range(26): z = R.uniform(-.42, .42); x = R.uniform(-.15, .15) * (1 - abs(z)); bille(.38 + x + z * .2, -.63, -.12 + z, .055, n)
@f
def coconut():
    p = mat('#6e4526', .95, coat=0); o = bille(-.4, .35, .1, .7, p); R.seed(8)
    for k in range(60): a = R.uniform(0, TAU); b = R.uniform(-1.2, 1.2); v = Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))); t = v.cross(Vector((.2, .1, 1))).normalized() * .14; c = Vector((-.4, .35, .1)) + v * .7; fil([c - t, c + v * .02, c + t], .014, mat('#9a6a3d', .9, coat=0))
    r = (.95, 0, .15); M = Euler(r).to_matrix(); c = Vector((.4, -.35, -.25)); q = tour(*c, [(0, -.6), (.4, -.48), (.62, -.2), (.68, .05), (.64, .06)], p); q.rotation_euler = r; w = tour(*c, [(.65, .05), (.64, .08), (.5, .06), (.46, -.12), (.3, -.32), (0, -.4)], mat('#ffffff', .35, coat=.5, sss=.3)); w.rotation_euler = r; bille(*(c + M @ Vector((0, 0, -.14))), .43, mat('#eef7f4', .04, coat=1, alpha=.7), (1, 1, .1), r)
@f
def almonds():
    R.seed(11); m = [mat(c, .55, coat=.2) for c in ('#b8713a', '#a86230', '#c58148')]
    for k, (x, y, z, a) in enumerate(((-.6, .2, -.45, .4), (.05, .35, -.42, 2.0), (.62, .15, -.45, -.5), (-.3, -.35, -.5, 1.2), (.38, -.4, -.48, -.2), (-.22, 0, -.1, .9), (.35, .05, -.08, 2.5), (.05, -.1, .26, .3))):
        q = Euler((.35, .2, a)); M = q.to_matrix(); o = fondre([bille(*(Vector((x, y, z)) + M @ Vector((t, 0, 0))), r, m[k % 3], (1, 1, .62), q) for t, r in ((-.12, .25), (.05, .23), (.22, .15), (.33, .08))], .02, 6, m[k % 3])
        [fil([Vector((x, y, z)) + M @ Vector((t, s * (.2 - abs(t + .05) * .45), .165 - abs(t + .05) * .18)) for t in (-.25, -.05, .2)], .009, mat('#7e451c', .7)) for s in (-.5, 0, .5)]
@f
def salmon():
    cyl(0, 0, -.55, 1.2, .1, laque('#ffffff'), 1.25, .03); s = mat('#ff8258', .3, coat=.6, sss=.25); bloc(-.05, .05, -.28, 1.5, .85, .42, s, .16, (0, 0, -.2)); g = mat('#ffc2a4', .4, coat=.4); M = Euler((0, 0, -.2)).to_matrix()
    for k in range(6): x = -.6 + k * .23; fil([Vector((-.05, .05, -.28)) + M @ Vector(v) for v in ((x + .1, -.44, -.12), (x, -.43, .1), (x + .02, -.3, .218), (x + .14, 0, .222), (x + .02, .32, .218))], .017, g)
    l = mat('#ffd93b', .3, coat=.7); [cyl(x, y, -.0, .24, .06, l, bev=.02, rot=(.25, .1, 0)) or cyl(x, y - .01, .034, .19, .02, mat('#fff3a6', .3, coat=.7, sss=.3), bev=.005, rot=(.25, .1, 0)) for x, y in ((-.25, .1), (.12, .02))]; v = mat('#4fa83c', .5); fil([(.4, -.1, 0), (.62, -.25, .08), (.85, -.3, .02)], .02, v); [bille(.45 + k * .055, -.14 - k * .025 + .05 * (-1) ** k, .06, .05, v, (.5, 1.3, .5)) for k in range(8)]
    [fil([(.35 + k * .13, -.75 + .1 * k, -.46), (.75 + k * .12, -.55 + .1 * k, -.44)], .045, mat('#5cb043', .4, coat=.5)) for k in range(3)]
@f
def fries():
    R.seed(5); m = [mat(c, .5, coat=.3) for c in ('#ffcf4a', '#f7bd35', '#ffd96b')]
    for k in range(26): x = -.55 + (k % 9) * .14; y = -.12 + .15 * (k // 9); bloc(x * 1.05, y, .32 + R.uniform(-.12, .3), .115, .115, 1.15, m[k % 3], .02, (R.uniform(-.1, .1), x * .35 + R.uniform(-.08, .08), R.uniform(0, 1)))
    r = laque('#e8311f'); plaque([(-.52, -1.05), (.52, -1.05), (.74, .18), (.4, .02), (0, -.06), (-.4, .02), (-.74, .18)], .08, r, (0, -.28, 0), bev=.03); plaque([(-.52, -1.05), (.52, -1.05), (.74, .45), (-.74, .45)], .08, r, (0, .34, 0), bev=.03); bloc(0, .03, -.98, 1.02, .55, .1, r, .03); cyl(0, -.34, -.5, .24, .04, mat('#ffd21e', .3, coat=.6), bev=.01, rot=(PI / 2, 0, 0))
@f
def springrolls():
    cyl(0, 0, -.55, 1.15, .1, laque('#2f9c95'), 1.2, .03); m = [mat(c, .45, coat=.5) for c in ('#d99140', '#c97f30')]
    for k, (x, y, z) in enumerate(((-.36, .1, -.32), (.02, .05, -.32), (.4, 0, -.32), (-.17, .06, .0), (.21, .0, .0))):
        a = Vector((.12, -.62, 0)); fil([Vector((x, y, z)) - a, Vector((x, y, z)) - a * .8, Vector((x, y, z)) + a * .8, Vector((x, y, z)) + a], .185, m[k % 2], rayons=[.8, 1, 1, .82]); e = Vector((x, y, z)) + a * 1.13; [tore(*(e + Vector((0, -.03 * j, 0))), .12 - .055 * j, .025, m[1 - k % 2], (PI / 2, 0, .2)) for j in range(2)]
    s = Vector((.82, -.42, -.4)); tour(*s, [(0, 0), (.22, 0), (.29, .2), (.26, .2), (.2, .08)], laque('#ffffff')); cyl(*(s + Vector((0, 0, .15))), .24, .03, mat('#e8451f', .1, coat=1), bev=.01); [bille(-.75 + .12 * k, -.45 - .05 * k, -.42, .13, mat('#5cb043', .45, coat=.3), (1.2, .8, .3), (.2, .2, k)) for k in range(3)]
@f
def eggplant():
    m = mat('#4a1f5e', .12, coat=1, sss=.05); fil([(-.75, .1, -.55), (-.3, .1, -.35), (.2, .1, .1), (.55, .1, .55)], .5, m, rayons=[.8, 1.15, .85, .5]); bille(-.78, .1, -.56, .4, m); v = mat('#5a9a3c', .5, coat=.3); d = Vector((.6, 0, .75)).normalized(); c = Vector((.56, .1, .56)); q = d.to_track_quat('Z', 'Y'); bille(*c, .3, v, (1, 1, .7), q.to_euler())
    for k in range(5): a = k * TAU / 5; e = q @ Vector((math.cos(a), math.sin(a), 0)); fil([c + e * .2, c + e * .3 - d * .15, c + e * .29 - d * .42], .1, v, rayons=[1, .9, .15])
    fil([c, c + d * .35, c + d * .5 + Vector((.12, 0, 0))], .075, v)
@f
def radish():
    p = mat('#e8336b', .2, coat=.9, sss=.12); w = mat('#fff4f2', .3, coat=.6); v = [mat(c, .45, coat=.3) for c in ('#4fa83c', '#6cc04a')]
    for x, y, z, s in ((-.45, .1, -.25, 1), (.4, .2, -.2, .95), (0, -.35, -.45, .85)):
        bille(x, y, z, .4 * s, p, (1, 1, 1.05)); fil([(x, y, z - .34 * s), (x + .03, y, z - .52 * s), (x + .1, y, z - .75 * s)], .1 * s, w, rayons=[1.2, .5, .1])
        for k in range(3): a = (k - 1) * .4 + x * .4; e = Vector((math.sin(a), 0, math.cos(a))); o = Vector((x, y, z + .36 * s)); fil([o, o + e * .4 * s], .035, v[1]); bille(*(o + e * .66 * s), .17 * s, v[k % 2], (.85, .3, 1.7), (0, a, 0))
@f
def leek():
    b = mat('#f6f8e2', .3, coat=.6, sss=.15); m = mat('#b9d97a', .35, coat=.5); v = [mat(c, .45, coat=.35) for c in ('#3f8f45', '#5aa850')]
    for x, y, a in ((-.28, .1, -.12), (.3, -.1, .12)):
        d = Vector((math.sin(a), 0, math.cos(a))); o = Vector((x, y, -1.0)); fil([o, o + d * .6, o + d * .95], .2, b, rayons=[1.05, .95, 1]); fil([o + d * .85, o + d * 1.25], .2, m)
        [fil([o + d * 1.15 + Vector((k * .05, 0, 0)), o + d * 1.6 + Vector((k * .13, -.05 * abs(k), 0)), o + d * (2.05 - .08 * abs(k)) + Vector((k * .27, -.1, 0))], .13, v[k % 2], rayons=[1, 1, .15]) for k in (-2, -1, 0, 1, 2)]; [fil([o + Vector((k * .05, 0, 0)), o + Vector((k * .09, -.02, -.17))], .015, b) for k in (-2, -1, 0, 1, 2)]
@f
def dragonfruit():
    p = mat('#f0317f', .35, coat=.6, sss=.1); v = mat('#8ecb4a', .45, coat=.3); o = Vector((-.38, .3, .1)); bille(*o, .66, p, (.95, .95, 1.2))
    for j, z in enumerate((-.45, -.05, .35, .68)):
        for k in range(6): a = k * TAU / 6 + j * .5; r = .62 * math.sqrt(max(.05, 1 - (z / .82) ** 2)); e = Vector((math.cos(a), math.sin(a), 0)); c = o + e * r + Vector((0, 0, z)); fil([c - e * .05, c + e * .12 + Vector((0, 0, .1)), c + e * .2 + Vector((0, 0, .3))], .11, p if j < 2 else v, rayons=[1, .8, .1])
    r = (1.3, 0, .15); M = Euler(r).to_matrix(); c = Vector((.5, -.45, -.25)); cyl(*c, .56, .22, p, bev=.07, rot=r); cyl(*(c + M @ Vector((0, 0, .1))), .5, .05, mat('#fffaf6', .3, coat=.6, sss=.3), bev=.015, rot=r); R.seed(9); n = mat('#231a22', .3)
    for k in range(70): a = k * 2.399; q = .45 * math.sqrt((k + .5) / 70); bille(*(c + M @ Vector((q * math.cos(a), q * math.sin(a), .128))), .018, n)
@f
def lychee():
    p = mat('#d8344a', .5, coat=.4, sss=.1); b = mat('#7a5a2c', .7)
    for x, y, z in ((-.5, .2, .05), (.12, .35, .2)):
        bille(x, y, z, .43, p); fil([(x, y, z + .4), (x * .5 - .1, .25, .95)], .03, b)
        for k in range(90): t = math.acos(1 - 2 * (k + .5) / 90); a = k * 2.399; e = Vector((math.cos(a) * math.sin(t), math.sin(a) * math.sin(t), math.cos(t))); bille(*(Vector((x, y, z)) + e * .42), .042, p)
    fil([(-.35, .25, .85), (-.05, .25, 1.05)], .035, b); bille(.2, .2, 1.0, .3, mat('#4fa83c', .4, coat=.4), (1.3, .5, .2), (0, .25, 0)); w = mat('#fff6f4', .08, coat=1, sss=.5)
    bille(.5, -.4, -.35, .4, w); tour(.5, -.4, -.38, [(0, -.42), (.25, -.36), (.4, -.17), (.43, .02), (.39, .02)], p); bille(-.25, -.5, -.6, .2, mat('#5a2614', .12, coat=1), (1.4, .85, .8), (0, .2, .3))
@f
def lemon():
    m = mat('#ffdf2e', .35, coat=.6, sss=.1); a = (0, 1.25, .2); fondre([bille(-.3, .25, .1, .58, m, (1.2, 1, 1), (0, -.3, 0)), bille(-.95, .25, -.1, .17, m), bille(.35, .25, .31, .17, m)], .03, 8, m); bille(.62, .2, .62, .28, mat('#4fa83c', .4, coat=.4), (1.3, .5, .2), (0, -.5, 0))
    r = (1.25, 0, .15); M = Euler(r).to_matrix(); c = Vector((.45, -.45, -.3)); cyl(*c, .55, .24, m, bev=.07, rot=r); cyl(*(c + M @ Vector((0, 0, .11))), .5, .05, mat('#fffbe0', .5), bev=.015, rot=r)
    for k in range(8): t = k * TAU / 8; plaque([(.06 * math.cos(t) + q * math.cos(t + e), .06 * math.sin(t) + q * math.sin(t + e)) for q, e in ((.02, 0), (.26, -.3), (.36, -.3), (.39, -.13), (.39, .13), (.36, .3), (.26, .3))], .05, mat('#fff07a', .12, coat=1, sss=.3), c + M @ Vector((0, 0, .14)), (r[0] - PI / 2, 0, r[2]), .016)
@f
def friedchicken():
    m = mat('#c9752a', .55, coat=.35); w = mat('#fff4e2', .4, coat=.4); R.seed(12)
    for x, y, z, a in ((-.35, .25, .1, -.5), (.35, -.25, -.15, .45)):
        d = Vector((math.sin(a), 0, -math.cos(a))); o = Vector((x, y, z + .3)); L = [bille(*o, .46, m), bille(*(o + d * .32), .36, m), bille(*(o + d * .6), .22, m)]
        for k in range(46): t = math.acos(1 - 2 * (k + .5) / 46); q = k * 2.399; e = Vector((math.cos(q) * math.sin(t), math.sin(q) * math.sin(t), math.cos(t))); L.append(bille(*(o + d * R.uniform(0, .3) + e * R.uniform(.36, .45)), R.uniform(.06, .11), m))
        fondre(L, .025, 2, m); fil([o + d * .7, o + d * 1.15], .085, w); [bille(*(o + d * 1.2 + Vector((s * .075, 0, 0))), .11, w) for s in (-1, 1)]
@f
def shrimp():
    c = [mat(q, .25, coat=.8, sss=.25) for q in ('#ff9a78', '#ffc0a4')]; cyl(0, 0, -.6, 1.15, .1, laque('#3f7bd8'), 1.2, .03)
    for x, y, z, s, g in ((-.6, .15, -.08, .85, 1), (.6, .15, -.08, .85, -1), (-.02, -.55, -.24, .66, 1)):
        n = 9
        for k in range(n): a = -.7 + k * .5; r = .36 * s; bille(x + g * r * math.cos(a), y, z + r * math.sin(a), (.2 - .011 * k) * s, c[k % 2], (.95, 1, .95))
        a = -.7 + n * .5; p = Vector((x + g * .36 * s * math.cos(a), y, z + .36 * s * math.sin(a))); [bille(*(p + Vector((g * .06, 0, -.1 + e * .12))), .13 * s, mat('#e8513a', .3, coat=.7), (1.3, .35, .55), (0, e * .6, 0)) for e in (-1, 1)]
    l = mat('#ffe14a', .3, coat=.6); bille(.75, -.55, -.42, .24, l, (1, .7, .7)); [bille(-.85 + .13 * k, -.45 - .06 * k, -.48, .12, mat('#5cb043', .45, coat=.3), (1.2, .8, .4)) for k in range(3)]
@f
def lasagna():
    cyl(0, 0, -.72, 1.2, .1, laque('#ffffff'), 1.25, .03); p = mat('#ffd98a', .45, coat=.4, sss=.1); s = mat('#c8321e', .3, coat=.7); b = mat('#fff4d8', .35, coat=.6, sss=.2); M = Euler((0, 0, -.35)).to_matrix(); R.seed(5)
    for k in range(4):
        z = -.56 + k * .27; bloc(0, 0, z, 1.45, 1.05, .08, p, .03, (0, 0, -.35)); bloc(0, 0, z + .1, 1.4, 1.0, .12, s if k % 2 == 0 else mat('#a8432a', .5, coat=.4), .04, (0, 0, -.35)); bloc(0, 0, z + .185, 1.42, 1.02, .05, b, .02, (0, 0, -.35))
        [bille(*(M @ Vector((R.uniform(-.68, .68), -.5, z + .1))), R.uniform(.04, .08), s) for _ in range(7)]
    f0 = mat('#ffc23a', .3, coat=.7, sss=.2); fondre([bloc(0, 0, .5, 1.48, 1.08, .1, f0, .04, (0, 0, -.35))] + [bille(*(M @ Vector((x, -.53, .5 - h))), .08, f0) for x, h in ((-.6, .1), (-.58, .2), (-.2, .08), (.15, .16), (.16, .28), (.55, .1))], .025, 5, f0)
    [bille(*(M @ Vector((R.uniform(-.6, .6), R.uniform(-.42, .42), .555))), R.uniform(.05, .1), mat('#c9782a', .5), (1, 1, .2)) for _ in range(9)]; [bille(x, -.05, .64, .15, mat('#3fa544', .4, coat=.4), (1.4, .8, .3), (0, r, r)) for x, r in ((-.12, .3), (.12, -.3))]
@f
def waffle():
    cyl(0, 0, -.55, 1.2, .1, laque('#ffffff'), 1.25, .03); m = mat('#d9953f', .45, coat=.4); n = mat('#e8ad58', .45, coat=.4); cyl(0, 0, -.36, .95, .16, m, bev=.06)
    for k in range(-3, 4): q = k * .26; L = math.sqrt(max(.02, .9 ** 2 - q * q)); bloc(q, 0, -.23, .08, 2 * L, .14, n, .025); bloc(0, q, -.23, 2 * L, .08, .14, n, .025)
    tore(0, 0, -.27, .9, .08, n); s = mat('#a8521a', .04, coat=1, alpha=.92); fondre([bille(.28 * math.cos(a) * (1 + .3 * math.sin(3 * a)), .28 * math.sin(a) * (1 + .3 * math.sin(3 * a)), -.13, .17, s, (1, 1, .4)) for a in np.linspace(0, TAU, 12)[:-1]] + [bille(0, 0, -.12, .25, s, (1, 1, .3))], .03, 6, s); bloc(0, 0, .0, .34, .34, .16, mat('#ffe98a', .3, coat=.6, sss=.3), .04, (0, 0, .4))
    for x, y in ((-.62, -.42), (.6, -.45), (.55, .45)): bille(x, y, -.05, .15, mat('#e8203f', .2, coat=1), (1, 1, 1.15)); bille(x, y, .1, .07, mat('#4fa83c', .5), (1.3, 1.3, .4))
@f
def bubbletea():
    tour(0, 0, -1.15, [(0, 0), (.44, 0), (.47, .03), (.62, 1.6), (.66, 1.62), (.6, 1.6)], mat('#eaf6ff', .03, coat=1, alpha=.25)); tour(0, 0, -1.11, [(0, 0), (.42, 0), (.56, 1.42), (0, 1.42)], mat('#d9a876', .3, coat=.6, sss=.25)); p = mat('#2b1512', .06, coat=1); R.seed(4)
    for k in range(44): z = -1.02 + (k // 11) * .13; a = k * TAU / 11 + (k // 11) * .3; r = .44 + .012 * (k // 11) * 1.1; bille(r * math.cos(a), r * math.sin(a), z, .078, p)
    tour(0, 0, .46, [(.67, 0), (.68, .05), (.62, .1), (.55, .26), (.3, .38), (0, .4)], mat('#ffffff', .05, coat=1, alpha=.35)); tore(0, 0, .48, .66, .035, laque('#ff8fc0')); fil([(.08, 0, .2), (.2, 0, .9), (.29, 0, 1.4)], .085, laque('#ff5a7e')); plaque(fleur(.2, 5) if 'fleur' in globals() else [(.2 * math.cos(k * TAU / 12), .2 * math.sin(k * TAU / 12)) for k in range(12)], .03, laque('#ff8fc0'), (0, -.55, -.05), (0, 0, 0), .01)
@f
def cupcake():
    tour(0, 0, -.95, [(0, 0), (.5, 0), (.7, .72), (.66, .74), (0, .7)], mat('#4fc3f7', .5, coat=.3)); [fil([(.51 * math.cos(a), .51 * math.sin(a), -.94), (.7 * math.cos(a), .7 * math.sin(a), -.24)], .035, mat('#8fdcff', .5, coat=.3)) for a in np.linspace(0, TAU, 25)[:-1]]; bille(0, 0, -.25, .7, mat('#c98544', .7, coat=.1), (1, 1, .35)); c = mat('#ff9cc4', .35, coat=.5, sss=.2)
    fil([(r * math.cos(a), r * math.sin(a), z) for a, r, z in ((t * TAU * 3.4, .5 * (1 - t) + .02, -.05 + .75 * t) for t in np.linspace(0, 1, 60))], .22, c, rayons=[1.05 - .6 * t for t in np.linspace(0, 1, 60)]); bille(0, 0, .15, .35, c, (1, 1, 1.2)); bille(0, -.02, .86, .15, laque('#e8203f')); fil([(0, -.02, .98), (.08, -.02, 1.16)], .018, mat('#5f8f35', .5)); R.seed(7)
    for k in range(34): a = R.uniform(0, TAU); t = R.uniform(0, .75); r = .5 * (1 - t) + .2; q = Vector((r * math.cos(a), r * math.sin(a), .02 + .72 * t)); e = Vector((R.uniform(-1, 1), R.uniform(-1, 1), R.uniform(-1, 1))).normalized() * .035; fil([q - e, q + e], .017, laque(('#ffd21e', '#4fc3f7', '#7ccb45', '#ffffff')[k % 4]))
if __name__ == '__main__':
    for n, g in F.items():
        if len(A) > 1 and n not in A[1:]: continue
        vider(); studio(1); g(); plat = n in ('egg', 'steak', 'beans', 'rice', 'cheese', 'pizza', 'lentils', 'oatmeal', 'kimchi', 'pho', 'spaghetti', 'sushi', 'curry', 'concarne', 'falafel', 'hotdog', 'poutine', 'couscous', 'salad', 'pancakes', 'donut', 'ramen', 'peas', 'sweetpotato', 'chocolate', 'hummus', 'dumplings', 'tofu', 'salmon', 'springrolls', 'almonds', 'shrimp', 'lasagna', 'waffle'); camera((0, -11, 9 if plat else 4), (0, 0, -.12 if n == 'pizza' else .15 if n in ('icecream', 'milk', 'garlic', 'sparkling') else -.1 if plat else 0), 100, 3.0 if n in ('icecream', 'chili') else 2.0 if n == 'pizza' else 2.85 if n in ('hotdog', 'banhmi', 'pineapple', 'coffee', 'peas', 'sweetpotato', 'milkshake', 'croissant', 'grapes', 'honey', 'leek', 'bubbletea', 'radish') else 2.6); rendre(f'{D}/food/{n}.webp', 320, 320, 48)
