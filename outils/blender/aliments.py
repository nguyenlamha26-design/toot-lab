# TOOT LAB — les 36 aliments. blender -b --factory-startup -P aliments.py -- <dossier rendus> [beans egg…]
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
if __name__ == '__main__':
    for n, g in F.items():
        if len(A) > 1 and n not in A[1:]: continue
        vider(); studio(1); g(); plat = n in ('egg', 'steak', 'beans', 'rice', 'cheese', 'pizza', 'lentils', 'oatmeal', 'kimchi', 'pho'); camera((0, -11, 9 if plat else 4), (0, 0, -.12 if n == 'pizza' else .15 if n in ('icecream', 'milk', 'garlic', 'sparkling') else -.1 if plat else 0), 100, 3.0 if n in ('icecream', 'chili') else 2.0 if n == 'pizza' else 2.6); rendre(f'{D}/food/{n}.webp', 320, 320, 48)
