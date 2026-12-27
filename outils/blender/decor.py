# TOOT LAB — logo, pièce, plante, sièges, nuages, ballon et trompette, icône, partage. blender -b --factory-startup -P decor.py -- <dossier rendus> [logo piece…]
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from corps import *
def plante(fanee):
    tour(0, 0, -1.2, [(0, 0), (.42, 0), (.45, .05), (.6, .8), (.66, .84), (.66, 1.0), (.58, 1.0), (.55, .85), (0, .8)], laque('#ff6b4a')); cyl(0, 0, -.36, .55, .06, mat('#5a3420', .9, coat=0))
    m = mat('#b7a04a' if fanee else '#35a852', .5, coat=.3); random.seed(2)
    for k in range(9):
        a = k * TAU / 9 + .3; r = .85 if fanee else .7 + .1 * (k % 3); h = (.15 if fanee else .95 + .35 * (k % 3)) - .35; x, y = math.cos(a), math.sin(a)
        P = [(0, 0, -.4), (x * r * .55, y * r * .55, .55 if fanee else h * .7), (x * r, y * r, -.35 if fanee else h)]
        fil(P, .035, m); bille(*P[-1], .3, m, (.5, .18, 1.25), (0, (.35 if not fanee else 2.9) * (1 if x > 0 else -1), a * .3))
def logo():
    cs = ['#ff5a3c', '#5b8df6', '#ff8fc0', '#ff5a3c', '#5b8df6', '#ff8fc0', '#ff5a3c']; x = -3.6
    for i, l in enumerate('TOOT LAB'):
        if l == ' ': x += .5; continue
        w = {'T': .98, 'O': 1.12, 'L': .88, 'A': 1.06, 'B': 1.0}[l]; c = cs[i if i < 4 else i - 1]
        texte(l, x + w / 2, 0, .12 * math.sin(i * 1.7), 1.6, laque(c), .2, .07, (0, .09 * math.sin(i * 2.1), 0)); x += w
def nuage(c):
    random.seed(5); m = mat(c, .9, coat=0, sss=.35); fondre([bille(math.cos(k * 1.05) * .62, 0, math.sin(k * 1.05) * .45, .42 + .1 * (k % 3), None) for k in range(6)] + [bille(0, -.1, 0, .65, None)], .04, 12, m)
def trompette():
    m = mat('#ffc23a', .14, .85, coat=.6); tour(-.25, 0, 0, [(.09, 0), (.09, 1.0), (.13, 1.35), (.3, 1.65), (.62, 1.85), (.66, 1.86), (.6, 1.82), (.2, 1.5), (.05, 1.2)], m, rot=(0, PI / 2 - .25, 0)); return m
if __name__ == '__main__':
    if veut('logo'): vider(); studio(1.1); logo(); camera((0, -14, 2.2), (-.13, 0, 0), 85, 7.9); rendre(f'{D}/logo.webp', 1200, 360, 64)
    if veut('piece'):
        vider(); mur = mat('#ffcf4a', .8, coat=0); bloc(0, 3, 2, 26, .3, 12, mur, 0); bloc(0, 0, -2.45, 26, 12, .6, mat('#ff8f5e', .55, coat=.2), 0)
        for i in range(-13, 14):
            for j in range(3): bloc(i * .82 + (j % 2) * .41, 2.8, -1.82 + j * .62, .78, .12, .58, mat('#fff1d6' if (i + j) % 5 else '#ffb9d3', .2, coat=.9), .05)
        bloc(0, 2.76, .12, 26, .24, .16, laque('#ffffff'), .05); cyl(0, -.2, -2.12, 2.5, .1, mat('#ff5a7e', .9, coat=0), bev=.05); cyl(0, -.2, -2.08, 2.05, .1, mat('#ffe9cf', .9, coat=0), bev=.05)
        for s in (-1, 1): bloc(s * 4.3, 2.4, 1.9, 2.1, .75, .13, laque('#ffffff'), .04)
        for x, c, h in ((-4.95, '#5b8df6', .75), (-4.55, '#ff5a3c', .95), (-3.75, '#ff8fc0', .6)): tour(x, 2.35, 1.96, [(0, 0), (.2, 0), (.22, .04), (.22, h * .7), (.12, h * .85), (.12, h), (0, h)], laque(c))
        for k in range(4): bloc(3.55 + k * .24, 2.35, 2.36, .2, .5, .78 - .06 * (k % 2), laque(['#5b8df6', '#ff5a3c', '#ffffff', '#ff8fc0'][k]), .03)
        bille(4.85, 2.35, 2.24, .28, laque('#ff5a3c'))
        lampe((-5, -7, 8), 4, 850, '#fff0d8'); lampe((6, -5, 4), 5, 280, '#ffd9ea'); monde('#fff2e4', .38); camera((0, -15, .9), (0, 0, .12), 50); rendre(f'{D}/scene/room.webp', 1600, 1200, 64, False, 84)
    for n, g, c, t in (('plant-fresh', lambda: plante(False), .3, 3.5), ('plant-wilted', lambda: plante(True), .3, 3.5), ('puff', lambda: nuage('#fff7e6'), 0, 2.6), ('puff-smelly', lambda: nuage('#c9d25a'), 0, 2.6)):
        if veut(n): vider(); studio(1); g(); camera((0, -12, 2), (0, 0, c), 100, t); rendre(f'{D}/scene/{n}.webp', 420, 420, 48)
    if veut('cushion'): vider(); studio(1); m = mat('#ff5a7e', .85, coat=0); fondre([bille(0, 0, 0, 1.3, m, (1.25, .9, .42)), bille(-1.2, 0, 0, .4, m), bille(1.2, 0, 0, .4, m)], .04, 12, m); camera((0, -12, 2), (0, 0, 0), 100, 3.8); rendre(f'{D}/scene/cushion.webp', 640, 260, 48)
    if veut('chair'): vider(); studio(1); m = mat('#c47a3a', .4, coat=.6); bloc(0, 0, .3, 3.2, 1.4, .24, m, .08); [bloc(x, y, -.35, .2, .2, 1.1, mat('#a5602a', .4, coat=.6), .05) for x in (-1.35, 1.35) for y in (-.5, .5)]; camera((0, -12, 2), (0, 0, -.2), 100, 3.8); rendre(f'{D}/scene/chair.webp', 640, 260, 48)
    if veut('bath'):
        import random
        vider(); studio(1); b = laque('#ffffff'); o = tour(0, 0, -.75, [(0, 0), (.95, 0), (1.25, .2), (1.45, 1.0), (1.55, 1.05), (1.55, 1.14), (1.42, 1.14), (1.3, .95), (0, .9)], b); o.scale = (1.12, .62, 1); [bille(x, -.55, -.78, .16, mat('#ffc42e', .2, .8)) for x in (-.95, .95)]; w = mat('#ffffff', .5, coat=.2, sss=.3); e = [mat(c, .08, coat=1, alpha=.45) for c in ('#bfe9ff', '#ffd0ea')]; H = random.Random(4)
        for k in range(46): x = -1.45 + 2.9 * (k + .5) / 46; bille(x, H.uniform(-.5, -.1), .38 + H.uniform(-.04, .16) * (1 - abs(x) / 2.2), H.uniform(.13, .24), w)
        for k in range(12): bille(H.uniform(-1.4, 1.4), -.6, .5 + H.uniform(0, .2), H.uniform(.05, .11), e[k % 2])
        j = laque('#ffd21e'); bille(1.05, -.62, .62, .2, j, (1.15, .9, .8)); bille(.98, -.66, .86, .14, j); bille(.84, -.7, .84, .06, laque('#ff7a2a'), (1.4, 1, .5)); bille(.92, -.79, .9, .022, laque('#2b1622'))
        camera((0, -12, 2), (0, 0, .02), 100, 3.8); rendre(f'{D}/scene/bath.webp', 640, 340, 48)
    if veut('trumpet'):
        vider(); studio(1); m = trompette(); fil([(-1.7, 0, -.42), (-.25, 0, 0)], .085, m); tore(-.95, 0, -.45, .42, .075, m, (PI / 2, 0, 0), (1.5, 1, 1)); [cyl(-1.15 + k * .22, -.1, -.1 + k * .05, .085, .75, mat('#fff1d6', .2, .6), bev=.02) for k in range(3)]; tour(-1.85, 0, -.46, [(.16, 0), (.15, .1), (.06, .22), (.06, .3)], m, rot=(0, PI / 2 - .25, 0))
        camera((0, -12, 2), (-.1, 0, -.05), 100, 4.2); rendre(f'{D}/scene/trumpet.webp', 560, 400, 48)
    if veut('balloon'): vider(); studio(1); b = mat('#ff5a3c', .12, coat=1, sss=.15); tour(0, 0, -.7, [(.16, -.32), (.13, -.2), (.1, 0), (.2, .12), (.75, .7), (.95, 1.25), (.7, 1.8), (.25, 2.02), (0, 2.05)], b); tore(0, 0, -1.02, .16, .035, b); camera((0, -12, 1), (0, 0, .15), 100, 2.9); rendre(f'{D}/scene/balloon.webp', 400, 400, 48)
    if veut('whistle'): vider(); studio(1); tour(-1.2, 0, .3, [(0, 0), (.3, 0), (.33, .04), (.33, 1.7), (.3, 1.74), (.14, 1.74)], laque('#ff5a3c'), rot=(0, PI / 2 + .25, 0)); fil([(.4, 0, -.1), (1.3, 0, -.33)], .06, mat('#d4dae6', .2, .9)); bille(1.42, 0, -.36, .2, laque('#5b8df6')); fil([(-1.75, 0, .44), (-1.2, 0, .3)], .15, laque('#fff1d6')); bloc(-.85, -.3, .23, .28, .12, .16, mat('#2a1540', .4), .03, (0, .25, 0)); camera((0, -12, 2), (-.1, 0, 0), 100, 4.0); rendre(f'{D}/scene/whistle.webp', 560, 400, 48)
    if veut('favicon'): scene('soulage'); [setattr(bpy.context.scene.camera, 'location', (0, -15, 1.6))]; camera((0, -15, 1.7), (0, 0, 1.48), 100, 2.05); rendre(f'{D}/favicon.png', 192, 192, 48)
