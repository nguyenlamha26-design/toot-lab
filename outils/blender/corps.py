# TOOT LAB — Pip (personnage à fenêtre), organes, trajet des aliments. Formes communes : bop-pop/outils/blender/base.py
# blender -b --factory-startup -P corps.py -- <dossier rendus> [pip-calme organe-colon portraits trajet decor…]
import os, sys, json; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', '..', '..', 'bop-pop', 'outils', 'blender')]
from base import *
from base import arguments
from bpy_extras.object_utils import world_to_camera_view
A = arguments(); D = A[0]; QUOI = A[1:]
PEAU = '#5b8df6'; W, H = 960, 1280
def corps():
    peau = mat(PEAU, .5, coat=.2, sss=.12)
    o = fondre([bille(0, 0, 1.42, .92, peau, (1.08, .9, .92)), bille(0, .05, -.45, 1.3, peau, (1, .78, 1.12)), bille(0, .05, .5, .9, peau, (1, .8, .7)),
                fil([(-.95, 0, .35), (-1.42, -.1, -.1), (-1.5, -.3, -.6)], .24, peau), fil([(.95, 0, .35), (1.42, -.1, -.1), (1.5, -.3, -.6)], .24, peau),
                bille(-.62, -.02, -1.85, .36, peau, (1, 1.25, .8)), bille(.62, -.02, -1.85, .36, peau, (1, 1.25, .8)),
                bille(-.66, .1, 2.14, .2, peau), bille(.66, .1, 2.14, .2, peau)], .035, 9, peau)
    coupe = plaque(arrondi(1.96, 2.4, .72, 14), 3, None, (0, -1.62, -.4), bev=0); bo = o.modifiers.new('c', 'BOOLEAN'); bo.object = coupe; bo.operation = 'DIFFERENCE'; bo.solver = 'EXACT'
    bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me; bpy.data.objects.remove(coupe); pose(o, peau, False)
    for p in me.polygons: p.use_smooth = True
    me.set_sharp_from_angle(angle=.9)
    plaque(arrondi(1.98, 2.42, .73, 14), .06, mat('#5a1740', .7, coat=0), (0, -.13, -.4), bev=.01)
    # bord de la fenêtre, posé sur le ventre
    pts = []
    for x, z in arrondi(2.0, 2.44, .74, 10):
        k = max(.05, 1 - (x / 1.3) ** 2 - ((z - .05) / 1.46) ** 2); pts.append((x, .05 - 1.014 * math.sqrt(k), z - .4))
    fil(pts, .06, laque('#fff3df'), True); return o
def tube(pts, r, m, n=60, bosses=0, amp=.12):                      # tuyau souple, avec bosses (côlon)
    P = [Vector(p) for p in pts]; L = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        for k in range(12): t = k / 12; L.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    L.append(P[-1]); return fil([tuple(p) for p in L], r, m, rayons=[1 + (amp * math.cos(i / (len(L) - 1) * bosses * TAU) if bosses else 0) for i in range(len(L))]), L
Y = -.55
PTS = {
  'oeso': [(0, Y, 1.0), (.02, Y, .6), (.1, Y, .42)],
  'grele': [(-.18, Y - .08, .0), (-.36, Y - .1, -.12), (-.3, Y - .1, -.34), (.0, Y - .12, -.36), (.32, Y - .1, -.38), (.36, Y - .1, -.56), (.05, Y - .12, -.58), (-.3, Y - .1, -.6), (-.36, Y - .1, -.79), (-.05, Y - .12, -.82), (.26, Y - .1, -.84), (.24, Y - .08, -1.02), (-.05, Y - .08, -1.02), (-.38, Y - .04, -1.03), (-.64, Y - .06, -1.0)],
  'colon': [(-.66, Y, -1.12), (-.7, Y, -.8), (-.7, Y, -.4), (-.66, Y, -.1), (-.3, Y - .02, -.14), (.2, Y - .02, -.14), (.64, Y, -.06), (.72, Y, -.4), (.72, Y, -.8), (.6, Y, -1.12), (.3, Y, -1.2)],
  'rectum': [(.3, Y, -1.2), (.08, Y, -1.24), (.0, Y - .02, -1.4), (0, Y - .02, -1.56)]}
def organes():
    G = {}
    G['oesophagus'] = [tube(PTS['oeso'], .085, mat('#ffb08a', .3, coat=.7, sss=.15))[0]]
    ro = mat('#ff6f6b', .28, coat=.8, sss=.15)
    G['stomach'] = [fondre([bille(.38, Y, .33, .3, ro, (1, .7, 1)), bille(.46, Y, .12, .25, ro, (1, .75, 1)), bille(.24, Y, -.0, .17, ro, (1.2, .8, .9)), bille(.02, Y, .0, .11, ro, (1.4, .9, .9)), bille(.14, Y, .44, .1, ro)], .02, 7, ro)]
    fo = mat('#a33a3f', .25, coat=.9); G['liver'] = [fondre([bille(-.5, Y + .02, .36, .32, fo, (1.05, .6, .78)), bille(-.14, Y + .04, .42, .2, fo, (1.5, .6, .6)), bille(-.62, Y + .02, .18, .2, fo, (.9, .7, 1))], .02, 9, fo),
        bille(-.36, Y - .17, .16, .085, mat('#7ed957', .2, coat=1), (.9, .9, 1.35), (0, .5, 0)), fondre([bille(x, Y - .12, .02 - x * .12, r, None, (1.3, .8, .9)) for x, r in ((-.12, .075), (0, .075), (.12, .07))], .02, 4, mat('#ffd76a', .4, coat=.4))]
    G['small-intestine'] = [tube(PTS['grele'], .1, mat('#ff9ec4', .28, coat=.8, sss=.15))[0]]
    G['colon'] = [tube(PTS['colon'], .15, mat('#d9679a', .3, coat=.8, sss=.12), bosses=19)[0]]
    G['rectum'] = [tube(PTS['rectum'], .115, mat('#ffcf5a', .3, coat=.8, sss=.12))[0]]
    return G
def visage_pip(o, e):
    noir = mat('#2a1540', .12, coat=1); blanc = mat('#ffffff', .3, emi=.5); z = 1.52
    def pt(x, h, k=.012): a, b = sur_face(o, x, h); return a + b * k
    def trait(L, r=.034): fil([pt(*q) for q in L], r, noir)
    for s in (-1, 1):
        p, n = sur_face(o, s * .36, z); q = n.to_track_quat('-Y', 'Z').to_euler()
        if e in ('calme', 'mange', 'choc'):
            k = 1.35 if e == 'choc' else 1; bille(*p, .15 * k, blanc, (1, .4, 1.12), q); v = p + n * .045 * k; dz = -.02 if e == 'mange' else 0
            bille(v.x - s * .02, v.y, v.z + dz, .09 if e == 'choc' else .105, noir, (1, .4, 1.1), q); bille(v.x - .03, v.y - .05, v.z + .045 + dz, .032, blanc, (1, .5, 1))
        elif e == 'force': trait([(s * .46, z + .1), (s * .28, z + .01)]); trait([(s * .28, z + .01), (s * .46, z - .08)])
        else: trait([(s * .24, z - .02), (s * .36, z + .09), (s * .48, z - .02)])
        p, n = sur_face(o, s * .62, z - .24); bille(*(p - n * .02), .13, mat('#ff6f9d' if e != 'force' else '#ff3d5a', .6), (1.2, .25, .8), n.to_track_quat('-Y', 'Z').to_euler())
        if e in ('force', 'choc'): trait([(s * .5, z + .3), (s * .26, z + (.2 if e == 'force' else .36))], .03)
    def bouche(r, ex, ez, langue=True):
        p, n = sur_face(o, 0, z - .34); q = n.to_track_quat('-Y', 'Z').to_euler(); bille(*p, r, mat('#6b1238', .4), (ex, .35, ez), q)
        if langue: bille(p.x, p.y - .03, p.z - r * ez * .45, r * .6, mat('#ff7d96', .4), (ex, .4, .6), q)
    if e == 'calme': trait([(-.17, z - .28), (0, z - .37), (.17, z - .28)])
    elif e == 'mange': bouche(.2, 1.15, .95)
    elif e == 'force': trait([(-.2, z - .33), (-.1, z - .28), (0, z - .34), (.1, z - .28), (.2, z - .33)])
    elif e == 'choc': bouche(.11, .9, 1.2, False)
    else: bouche(.2, 1.35, .75)
def cam(): return camera((0, -15, .9), (0, 0, .12), 100, None)
def scene(e='calme'): vider(); studio(.9); lampe((0, -6, -.4), 2, 60, '#fff0e0', (0, 0, -.4)); o = corps(); visage_pip(o, e); G = organes(); cam(); return o, G
def veut(n): return not QUOI or n in QUOI
if __name__ == '__main__':
    for e in ('calme', 'mange', 'force', 'soulage', 'choc'):
        if veut('pip-' + e): scene(e); rendre(f'{D}/pip/{e}.webp', W, H, 64, q=88)
    for g in ('oesophagus', 'stomach', 'liver', 'small-intestine', 'colon', 'rectum'):
        if veut('organe-' + g):
            _, G = scene()
            for o in bpy.data.objects:
                if o.type in ('MESH', 'CURVE') and o not in G[g]: o.is_holdout = True
            rendre(f'{D}/organs/{g}.webp', W, H, 48, q=88)
    if veut('portraits'):
        vues = {'oesophagus': (0, .7, .62), 'stomach': (.3, .2, .85), 'liver': (-.35, .28, .95), 'small-intestine': (-.02, -.5, 1.25), 'colon': (0, -.65, 1.75), 'rectum': (.12, -1.38, .62)}
        for g, (x, z, t) in vues.items():
            vider(); studio(.9); G = organes()
            for o in [o for k, L in G.items() if k != g for o in L]: bpy.data.objects.remove(o)
            camera((x + t * .8, -14, z + t * 1.6), (x, Y, z), 85, t * 1.15); rendre(f'{D}/organs/{g}-portrait.webp', 420, 420, 48)
    if veut('trajet'):
        scene(); s = bpy.context.scene; s.render.resolution_x, s.render.resolution_y = W, H; bpy.context.view_layer.update(); R = {}
        E = [(.0, Y, 1.18), (0, Y, 1.0)]; ES = [(.3, Y, .3), (.42, Y, .12), (.24, Y, .0), (.02, Y, .0), (-.18, Y, .0)]
        for n, P in (('mouth', E), ('oesophagus', PTS['oeso']), ('stomach', [PTS['oeso'][-1]] + ES), ('small', PTS['grele']), ('colon', [PTS['grele'][-1], (-.6, Y, -1.0)] + PTS['colon'][1:]), ('rectum', PTS['rectum'])):
            L = tube(P, .01, None)[1]; R[n] = [[round(q.x, 4), round(1 - q.y, 4)] for q in (world_to_camera_view(s, s.camera, p) for p in L[::3] + [L[-1]])]
        open(f'{D}/trajet.js', 'w').write('// Written by outils/blender/corps.py: path of the food, as fractions of the character image.\nconst PATHS = ' + json.dumps(R, separators=(',', ':')) + ';\n')
