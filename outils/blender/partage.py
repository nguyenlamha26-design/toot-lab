# TOOT LAB — image de partage 1200×630, montée à partir des rendus (en dernier). blender -b --factory-startup -P partage.py -- <dossier rendus>
import bpy, sys, os, numpy as np
D = os.path.abspath(sys.argv[sys.argv.index('--') + 1])
def lire(f): i = bpy.data.images.load(f'{D}/{f}'); w, h = i.size; x = np.empty(w * h * 4, np.float32); i.pixels.foreach_get(x); return x.reshape(h, w, 4)[::-1]
def taille(x, w):
    h = round(x.shape[0] * w / x.shape[1]); p = np.concatenate([x[..., :3] * x[..., 3:], x[..., 3:]], 2); n = 3; Y = np.clip(((np.arange(h * n) + .5) * x.shape[0] / (h * n)).astype(int), 0, x.shape[0] - 1); X = np.clip(((np.arange(w * n) + .5) * x.shape[1] / (w * n)).astype(int), 0, x.shape[1] - 1)
    return p[Y][:, X].reshape(h, n, w, n, 4).mean((1, 3))
F = taille(lire('scene/room.webp'), 1200)[215:845, :, :3].copy()
def poser(f, x, y, w):
    s = taille(lire(f), w); h = s.shape[0]; y0, y1 = max(0, y), min(630, y + h); x0, x1 = max(0, x), min(1200, x + w); s = s[y0 - y:y1 - y, x0 - x:x1 - x]; F[y0:y1, x0:x1] = s[..., :3] + F[y0:y1, x0:x1] * (1 - s[..., 3:])
poser('scene/plant-fresh.webp', 960, 330, 230); poser('scene/puff-smelly.webp', 820, 420, 150); poser('scene/puff.webp', 930, 350, 90); poser('pip/soulage.webp', 440, 15, 455); poser('food/beans.webp', 60, 330, 200); poser('food/broccoli.webp', 230, 250, 170); poser('food/egg.webp', 240, 420, 180); poser('logo.webp', 20, 25, 470)
o = bpy.data.images.new('p', 1200, 630); o.pixels.foreach_set(np.concatenate([F[::-1], np.ones((630, 1200, 1), np.float32)], 2).astype(np.float32).ravel()); s = bpy.context.scene; s.view_settings.view_transform = 'Standard'; r = s.render.image_settings; r.file_format = 'JPEG'; r.quality = 88; r.color_mode = 'RGB'; o.save_render(f'{D}/partage.jpg', scene=s)
