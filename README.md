# TOOT LAB

Un simulateur de pets et de rots, en anglais, qui explique la digestion. On nourrit Pip, on suit le repas organe par organe,
puis on laisse sortir le gaz : le son dépend du repas, du muscle et de ses mouvements, de la poussée, du siège ou de la bouche (35 pets, 21 rots), et une fiche dit pourquoi.
Aucune installation, aucun compte, aucune bibliothèque.

| Fichier | Rôle |
|---|---|
| `science.js` | 84 aliments, modèle du gaz, étapes de la digestion, explications |
| `sound.js` | synthèse du son (aucun enregistrement ; réglé sur les mesures d'environ 80 vrais pets et 40 vrais rots, Wikimedia Commons et vidéos de référence : cadence, régularité, timbre, durée, aucun son copié) : la pression ouvre, le muscle referme |
| `app.js` | repas, trajet, commandes, nuages, comparaisons de sons |
| `rendus/` | images Blender, et `trajet.js` (chemin des aliments dans l'image) |

Les quantités de gaz, les hauteurs et l'odeur viennent d'un modèle simplifié : elles comparent les aliments entre eux. Les sources sont au bas de la page.

**Accessibilité** : tout se fait au clavier, les bruits sont écrits à l'écran et résumés pour les lecteurs d'écran, le téléphone vibre avec le son,
les animations se calment si l'appareil le demande, le trajet avance au rythme de la personne.

## Voir en local

```
node univers-creatif/serveur.js     puis  http://localhost:8770/toot-lab/
```

## Images (Blender 4.5)

Les scripts de `outils/blender` réutilisent `bop-pop/outils/blender/base.py`.

```
blender -b --factory-startup -P corps.py    -- ../../rendus [pip-calme organe-colon portraits trajet…]
blender -b --factory-startup -P aliments.py -- ../../rendus [beans egg…]
blender -b --factory-startup -P decor.py    -- ../../rendus [logo piece plant-fresh…]
blender -b --factory-startup -P zooms.py    -- ../../rendus [teeth villi microbes…]
blender -b --factory-startup -P partage.py  -- <chemin absolu de rendus>     (en dernier)
```

`BOP_ESSAI=1` : brouillon rapide ; `BOP_FILS=4` : limite le processeur.

## Publier

```
git subtree split --prefix toot-lab -b toot-lab-pages
git push toot-lab toot-lab-pages:main
```
