# Interface graphique et tactile

[Sommaire](../README.md) · [Référence](../reference/classes/graphique.md)

senna dessine ses fenêtres avec **Qt**, une bibliothèque qui marche sur Windows, Linux, macOS et Raspberry Pi. Trois classes s'en occupent :

| Classe | Rôle |
| --- | --- |
| `QtTool` | créer les fenêtres, dessiner, écouter l'écran tactile. C'est la seule classe de senna qui parle à Qt |
| `GraphicTheme` | l'apparence : couleurs, polices, tailles, décorations |
| `TouchTool` | reconnaître un geste : appui, appui long, glissement... Il calcule seulement, il n'a pas besoin de Qt |

> Qt est facultatif. Sans lui, ou sans écran, `QtTool` renvoie `False` ou `None`, et le reste de senna fonctionne normalement. Pour l'installer : [Installation](../installation.md#interface-graphique).

> Pour une application complète, tu n'as pas besoin de dessiner toi-même : utilise les [éléments graphiques](elements-graphiques.md) (boutons, jauges, cartes...). Cette page explique ce qu'il y a dessous.

## Une première fenêtre

Crée ce fichier à la racine du dossier de senna, puis lance-le avec le Python de `.venv` :

```python
from classes.tools.qtTools.qtTool import QtTool

values = {"light": 60}


def draw(painter, width, height):
    QtTool.draw_rectangle(painter, (0, 0, width, height), "#0b0c0f")
    QtTool.draw_rectangle(painter, (20, 20, width - 40, height - 40), "#24272e", secondColor="#1a1c21", radius=20)
    QtTool.draw_arc(painter, (60, 60, width - 120, height - 120), "#3a3f48")
    QtTool.draw_arc(painter, (60, 60, width - 120, height - 120), "#ff8a3d", percentage=values["light"])
    QtTool.draw_text(painter, (0, 0, width, height), f"{values['light']} %", "#f3f5f7", size=36, alignment="center")


def receive_gesture(gesture, point):
    if gesture == "tap":
        values["light"] = (values["light"] + 10) % 110
        QtTool.redraw_widget(window)


if QtTool.create_application("ma fenêtre"):
    window = QtTool.create_window("Lumière", 400, 400, drawMethod=draw)
    QtTool.listen_touch(window, receive_gesture)
    QtTool.show_widget(window)
    QtTool.run_application()
else:
    print("Qt n'est pas installé, ou il n'y a pas d'écran")
```

Chaque appui, au doigt ou à la souris, ajoute 10 % à la jauge.

## Comment ça marche

```mermaid
flowchart LR
    finger["Doigt ou souris"] --> qt["Qt"]
    qt --> qtTool["QtTool<br/>listen_touch"]
    qtTool --> touchTool["TouchTool<br/>quel geste ?"]
    touchTool --> method["Ta méthode<br/>receive_gesture"]
    method --> redraw["redraw_widget"]
    redraw --> draw["Ta méthode<br/>draw"]
```

- Une **zone** (`area`) s'écrit `(gauche, haut, largeur, hauteur)`, en pixels.
- Une **couleur** s'écrit `#` suivi de 6 caractères : `"#ff8a3d"`.
- `draw` est appelée par Qt quand il faut dessiner. Quand une valeur change, appelle `redraw_widget`.

## Les gestes

| Geste | Quand |
| --- | --- |
| `press` | le doigt se pose |
| `drag` | le doigt se déplace, à chaque mouvement |
| `tap` | appui court, sans bouger |
| `longPress` | appui d'au moins 0,6 seconde, sans bouger |
| `swipeLeft`, `swipeRight`, `swipeUp`, `swipeDown` | glissement rapide |
| `release` | le doigt quitte l'écran, toujours en dernier |

Les durées et les distances sont dans `globalValues/touchValues.py`. Pour faire défiler une liste au doigt, utilise `QtTool.enable_touch_scroll`. Un seul doigt est reconnu : le zoom à deux doigts n'existe pas encore.

## Deux règles importantes

**1. Seul le programme principal touche aux fenêtres.** Un autre thread doit passer par `call_in_window` :

```python
QtTool.call_in_window(QtTool.redraw_widget, window)
```

**2. Une erreur dans ta méthode n'arrête pas la fenêtre.** Elle est écrite dans le terminal, ou donnée à la méthode choisie avec `QtTool.set_error_method`.

## Changer l'apparence

`GraphicTheme` contient le thème de base de senna : fond sombre, cartes arrondies, lumière orange. Au lieu d'écrire une couleur dans ton code, demande-la au thème :

```python
from classes.graphics.graphicTheme import GraphicTheme

theme = GraphicTheme(readOnly=False)
print(theme.get_color("accent"))    # #ff8a3d
print(theme.get_size("radius"))     # 20
```

Pour changer l'apparence sans coder, écris un fichier JSON avec **seulement** ce qui change :

```json
{
    "themeColors": {"accent": "#2fd6f7"},
    "themeSizes": {"radius": 5}
}
```

```python
theme.load_theme("monTheme.json")
```

Si une valeur du fichier est mauvaise, `load_theme` renvoie `False` et le thème ne change pas. Un [mod](mods.md) peut aussi remplacer tout le thème de base. Les noms possibles sont dans `globalValues/graphicThemeValues.py`.

## Dessiner vite

Les ombres et les lumières sont lentes à dessiner. Dessine-les une seule fois en mémoire, puis montre l'image :

```python
background = QtTool.create_picture(400, 400, draw_background)   # une seule fois
QtTool.draw_picture(painter, (0, 0, 400, 400), background)      # dans ta méthode draw
```
