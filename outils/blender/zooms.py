# TOOT LAB — vues rapprochées de la digestion. blender -b --factory-startup -P zooms.py -- <dossier rendus> [teeth villi…]
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', '..', '..', 'bop-pop', 'outils', 'blender')]
from base import *
from base import arguments
from mathutils import Euler, Vector
A = arguments(); D = A[0]; F = {}; R = random.Random(3)
def f(g): F[g.__name__] = g; return g
def fond(c): bloc(0, 2.4, 0, 9, .3, 9, mat(c, .7, coat=.1), 0)
@f
def teeth():                                                      # deux rangées de dents, une bouchée, de la salive
    fond('#8c1f45'); g = mat('#ff8fa8', .3, coat=.8, sss=.2); d = mat('#fffaf0', .15, coat=1, sss=.2)
    for s in (1, -1):
        fil([(-2.4, .5, s * 1.75), (-1.1, 0, s * 1.6), (0, -.1, s * 1.55), (1.1, 0, s * 1.6), (2.4, .5, s * 1.75)], .5, g)
        for k in range(5): x = (k - 2) * .72; fondre([bille(x + a, -.1 + .08 * abs(k - 2), s * (1.12 - b), .27, d, (.9, .9, 1.1)) for a, b in ((-.15, 0), (.15, 0), (-.13, .35), (.13, .35))], .03, 8, d)
    fondre([bille(.5 * math.cos(a), -.2, .3 * math.sin(a), .33, None) for a in range(6)], .04, 9, mat('#e0a04a', .6, coat=.4)); [bille(R.uniform(-1.6, 1.6), -.7, R.uniform(-.55, .55), R.uniform(.05, .13), mat('#cfefff', .03, coat=1, alpha=.55)) for _ in range(22)]; [bille(R.uniform(-.9, .9), -.6, R.uniform(-.4, .4), R.uniform(.05, .1), mat('#e0a04a', .6)) for _ in range(9)]
@f
def swallow():                                                    # la gorge : épiglotte rabattue sur la voie d'air
    fond('#ffd0b8'); c = mat('#ff8f8a', .3, coat=.7, sss=.15); a = mat('#8fd0f5', .3, coat=.7)
    fil([(-.2, 0, 2.6), (-.1, 0, 1.2), (.45, 0, .1), (.75, 0, -1.2), (.8, 0, -2.6)], .62, c); fil([(-.2, -.45, 2.6), (-.1, -.45, 1.2), (.45, -.45, .1), (.75, -.45, -1.2), (.8, -.45, -2.6)], .36, mat('#a82a4c', .5))
    fil([(-.75, 0, -.35), (-.85, 0, -1.3), (-.85, 0, -2.6)], .5, a); fil([(-.75, -.4, -.45), (-.85, -.4, -1.3), (-.85, -.4, -2.6)], .28, mat('#d9f2ff', .5)); [fil([(-.85 + .5 * math.sin(t), -.5 * math.cos(t), -1.0 - k * .42) for t in np.linspace(-1.2, 1.2, 9)], .07, laque('#5b8df6')) for k in range(4)]
    fil([(-.05, -.5, .3), (-.55, -.62, .12), (-1.25, -.55, -.12)], .17, laque('#ffc42e'), rayons=[.8, 1.2, .6]); bille(.38, -.85, .55, .34, mat('#c07a35', .6, coat=.5), (1, .9, 1.15)); [bille(.05 - .1 * k, -.8, 1.15 + .3 * k, .09, mat('#c07a35', .6)) for k in range(3)]
@f
def squeeze():                                                    # péristaltisme : l'anneau se serre derrière la bouchée
    fond('#ffe1c9'); m = mat('#ff9d7a', .3, coat=.7, sss=.2); Z = np.linspace(2.6, -2.6, 40); r = [.85 - .55 * math.exp(-((z - .75) / .38) ** 2) + .16 * math.exp(-((z + .35) / .5) ** 2) for z in Z]
    fil([(0, .3, float(z)) for z in Z], 1, m, rayons=r); fil([(0, -.33, float(z)) for z in Z], 1, mat('#a8324a', .5), rayons=[q * .62 for q in r]); bille(0, -.85, -.4, .46, mat('#c07a35', .6, coat=.5), (1, .75, 1.1))
    j = laque('#ffd21e'); [plaque([(-.5, 0), (0, .42), (0, .17), (.55, .17), (.55, -.17), (0, -.17), (0, -.42)], .14, j, (s * 1.35, -.6, .75), (0, 0 if s > 0 else PI, 0), .04) for s in (1, -1)]
    plaque([(-.5, 0), (0, .42), (0, .17), (.55, .17), (.55, -.17), (0, -.17), (0, -.42)], .14, laque('#5b8df6'), (1.5, -.6, -1.2), (0, -PI / 2, 0), .04)
@f
def acid():                                                       # paroi de l'estomac : mucus, puits, enzymes qui coupent une protéine
    fond('#ffb3a1'); p = mat('#ff6f6b', .3, coat=.8, sss=.2)
    for k in range(9): x = (k - 4) * .62; bille(x, .5, -1.95 + .08 * (k % 2), .5, p, (.72, .9, 1.35)); [bille(x + .3, .1, -1.35 - .22 * j, .1, mat('#a82a4c', .5)) for j in range(3)]
    fil([(x, 0, -1.2 + .08 * math.sin(x * 3)) for x in np.linspace(-2.8, 2.8, 24)], .19, mat('#eafff0', .05, coat=1, alpha=.5)); c = [mat(q, .3, coat=.6) for q in ('#d9483b', '#e8705a')]
    for k in range(17): bille(-1.7 + k * .21 + (.35 if k > 8 else 0), -.2, .65 + .38 * math.sin(k * .85) - (.25 if k > 8 else 0), .17, c[k % 2])
    fondre([bille(.35 + .42 * math.cos(a), -.3, 1.05 + .42 * math.sin(a), .22, None) for a in np.linspace(.6 - PI / 2 + .5, TAU - PI / 2 - .5, 11)], .03, 8, laque('#5b8df6')); [bille(R.uniform(-2, 2), -.4, R.uniform(-.9, 1.9), R.uniform(.05, .12), mat('#d8f25a', .05, coat=1, alpha=.7)) for _ in range(30)]
@f
def gate():                                                       # pylore : un anneau qui laisse passer de petites portions
    fond('#ffc2ae'); p = mat('#ff6f6b', .28, coat=.8, sss=.15); [tore(0, .5 - .25 * k, 0, 1.75 - .38 * k, .36, p, (PI / 2, 0, 0)) for k in range(4)]; cyl(0, .5, 0, .5, .1, mat('#5a1230', .6), rot=(PI / 2, 0, 0))
    m = mat('#ffd98a', .3, coat=.8); [bille(.62 * math.cos(k * 2.4) * (k / 9), -.55 - .06 * k, .62 * math.sin(k * 2.4) * (k / 9), .15, m) for k in range(9)]; b = mat('#c07a35', .6, coat=.4); [bille(1.25 * math.cos(a), -.85, 1.25 * math.sin(a), .27, b) for a in (.7, 2.4, 4.0, 5.4)]
@f
def bile():                                                       # la bile coupe une goutte de graisse en gouttelettes
    fond('#cfe8a4'); g = mat('#ffc93a', .08, coat=1, sss=.25); v = mat('#5fae3a', .25, coat=.8)
    def goutte(x, y, z, r, n): bille(x, y, z, r, g); [(lambda q: (bille(*(Vector((x, y, z)) + q * r * 1.06), r * .15 + .02, v), fil([Vector((x, y, z)) + q * r * .8, Vector((x, y, z)) + q * r * 1.05], .02, v)))(Vector((math.cos(k * 2.4) * math.sin(math.acos(1 - 2 * (k + .5) / n)), -abs(math.sin(k * 2.4) * math.sin(math.acos(1 - 2 * (k + .5) / n))), 1 - 2 * (k + .5) / n))) for k in range(n)]
    goutte(-1.0, 0, .55, .82, 26); goutte(.55, 0, .95, .42, 16); goutte(1.45, 0, .6, .33, 14); goutte(.45, 0, -.15, .36, 14); goutte(1.25, 0, -.45, .28, 12); goutte(-.55, 0, -1.0, .3, 12); goutte(.4, 0, -1.2, .24, 10); goutte(1.35, 0, -1.4, .2, 10); goutte(-1.45, 0, -1.2, .22, 10)
@f
def villi():                                                      # tapis de villosités, sucres et protéines absorbés
    fond('#ffd3e2'); m = [mat(c, .3, coat=.7, sss=.25) for c in ('#ff8fb8', '#ff7dab', '#ffa3c6')]
    for r in range(3):
        for k in range(8): x = (k - 3.5) * .66 + (r % 2) * .33; h = 1.75 + .3 * math.sin(k * 2.1 + r); y = 1.1 - r * .7; b = -2.4 - r * .12; fil([(x, y, b), (x + .05, y, b + h * .6), (x + .1 * math.sin(k + r), y, b + h + .35)], .27, m[(k + r) % 3], rayons=[1.05, 1, .8]); bille(x + .1 * math.sin(k + r), y, b + h + .35, .218, m[(k + r) % 3], (1, 1, 1.2))
        if r == 2: [fil([(q - .08, .1 - .75, -2.4), (q - .08, -.66, -1.1), (q + .08, -.66, -1.1), (q + .08, -.66, -2.4)], .035, mat('#d9202f', .3, coat=.6)) for q in [(k - 3.5) * .66 for k in range(8)]]
    C = [mat(c, .2, coat=.9) for c in ('#ffffff', '#ffd21e', '#5b8df6', '#d9483b')]
    for k in range(38): x, z = R.uniform(-2.2, 2.2), R.uniform(-.1, 2.1); c = C[k % 4]; (bloc(x, -.5, z, .2, .2, .2, c, .04, (R.random(), R.random(), 0)) if k % 4 == 0 else bille(x, -.5, z, .11, c))
@f
def microbes():                                                   # bactéries, fibre et bulles
    fond('#a83a72'); C = [mat(c, .3, coat=.8, sss=.15) for c in ('#7ccb45', '#4fc3f7', '#ffb02e', '#c79bff')]; n = mat('#2a1540', .2, coat=1); w = mat('#ffffff', .3)
    fil([(-2.4, .2, -.5), (-1, .1, .1), (.3, .1, -.3), (1.4, .1, .2), (2.5, .2, 0)], .17, mat('#d9b36a', .7)); fil([(-2.4, .3, .9), (-.8, .2, .6), (.8, .2, 1.0), (2.5, .3, .7)], .11, mat('#c79a4e', .7))
    for k, (x, z, a, s) in enumerate(((-1.35, .85, .4, 1), (.05, .42, -.3, 1.1), (1.35, 1.1, .9, .9), (-1.2, -.95, -.5, 1.05), (.4, -1.15, .3, .95), (1.55, -.6, 1.2, 1), (-.15, 1.65, .1, .8), (-2.0, -.1, 1.3, .75))):
        d = Vector((math.cos(a), 0, math.sin(a))) * .38 * s; c = Vector((x, -.4, z)); fil([c - d, c - d * .5, c + d * .5, c + d], .27 * s, C[k % 4]); [bille(*(c + s2 * d), .27 * s, C[k % 4]) for s2 in (1, -1)]
        [(bille(c.x + e * .12 * s, c.y - .27 * s, c.z + .07 * s, .075 * s, w), bille(c.x + e * .12 * s, c.y - .33 * s, c.z + .07 * s, .042 * s, n)) for e in (1, -1)]; fil([(c.x - .08 * s, c.y - .29 * s, c.z - .08 * s), (c.x, c.y - .3 * s, c.z - .12 * s), (c.x + .08 * s, c.y - .29 * s, c.z - .08 * s)], .016 * s, n)
    [bille(R.uniform(-2.1, 2.1), -.8, R.uniform(-1.9, 2), R.uniform(.06, .2), mat('#f6ffb0', .03, coat=1, alpha=.4)) for _ in range(26)]
@f
def water():                                                      # le côlon récupère l'eau, le reste se tasse
    fond('#ffd3e2'); c = mat('#d9679a', .3, coat=.8, sss=.12); [fil([(x, .2, s * (1.75 + .16 * math.cos(x * 3.4))) for x in np.linspace(-2.8, 2.8, 40)], .5, c) for s in (1, -1)]; m = mat('#8a5228', .6, coat=.3)
    [fondre([bille(x + .22 * math.cos(a) * r, 0, .24 * math.sin(a) * r, .3 * r + .06, None) for a in range(6)], .04, 8, m) for x, r in ((-1.75, .8), (-.75, 1), (.3, 1.05), (1.35, .95))]; w = mat('#5cc4ff', .04, coat=1, alpha=.8); j = laque('#ffffff')
    for k in range(5):
        for s in (1, -1): x = -1.7 + k * .85 + (.2 if s > 0 else -.1); z = s * (.88 + .1 * (k % 2)); bille(x, -.5, z, .13, w); fil([(x, -.5, z + s * .06), (x, -.5, z + s * .28)], .1, w, rayons=[1, .08]) if s > 0 else fil([(x, -.5, z + .06), (x, -.5, z + .28)], .1, w, rayons=[1, .08])
    [plaque([(-.2, 0), (0, .24), (.2, 0), (.08, 0), (.08, -.24), (-.08, -.24), (-.08, 0)], .1, j, (x, -.75, s * 1.6), (0, 0 if s > 0 else PI, 0), .03) for x in (-1.3, 0, 1.3) for s in (1, -1)]
@f
def sensors():                                                    # rectum : nerfs qui trient gaz, liquide et solide ; deux anneaux
    fond('#ffe9b8'); m = mat('#ffcf5a', .3, coat=.8, sss=.12); Z = np.linspace(2.5, -2.5, 36); r = [1.25 - .85 / (1 + math.exp((z + .55) * 5)) for z in Z]
    fil([(0, .5, float(z)) for z in Z], 1, m, rayons=r); fil([(0, -.35, float(z)) for z in Z], 1, mat('#c97a1c', .5), rayons=[max(.1, q * .72) for q in r])
    [tore(s * .0, -.2, z, .62, .2, laque(c), (0, 0, 0)) for s, z, c in ((1, -1.25, '#ff8fc0'), (1, -1.85, '#5b8df6'))]; [bille(R.uniform(-.5, .5), -1.25, R.uniform(.7, 1.8), R.uniform(.12, .26), mat('#f6ffb0', .03, coat=1, alpha=.5)) for _ in range(9)]
    fondre([bille(.2 * math.sin(k * 2), -1.2, .05 + k * .12, .27, None) for k in range(3)], .04, 8, mat('#8a5228', .6, coat=.4)); e = mat('#ff5a3c', .3, coat=.8)
    for s in (1, -1): [(fil([(s * 2.3, -.6, z + .3), (s * 1.5, -.9, z + .1), (s * .95, -1.2, z)], .045, e), bille(s * .95, -1.2, z, .11, e)) for z in (1.5, .8, .1)]
if __name__ == '__main__':
    for n, g in F.items():
        if len(A) > 1 and n not in A[1:]: continue
        vider(); studio(1); g(); camera((0, -14, 1), (0, 0, 0), 100, 4.1); rendre(f'{D}/zoom/{n}.webp', 480, 480, 48, False, 86)
