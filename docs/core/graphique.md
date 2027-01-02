# Interface graphique et tactile

[Sommaire](../README.md) · [Référence](../reference/classes/graphique.md)

senna dessine ses fenêtres avec **Qt**, une bibliothèque qui marche sur Windows, Linux, macOS et Raspberry Pi. Trois classes s'en occupent :

| Classe | Rôle |
| --- | --- |
| `QtTool` | créer les fenêtres, dessiner, écouter l'écran tactile. C'est la seule classe de senna qui parle à Qt |
| `GraphicTheme` | l'apparence : couleurs, polices, tailles, décorations |
| `GraphicThemeManager` | les thèmes que l'utilisateur peut choisir |
| `GraphicThemeTool` | le calcul des couleurs et la création des thèmes |
| `PictureTool` | la lecture des photos et des fonds d'écran |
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

### Les flèches du clavier

`window.set_arrow_method(ma_methode)` appelle ta méthode avec `"left"`, `"right"`, `"up"` ou `"down"` (les constantes `ARROW_LEFT`... de `globalValues`). Rien n'est envoyé pendant que l'utilisateur écrit dans un champ, ni quand l'écran est verrouillé. Dans un navigateur, c'est pareil.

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

### Choisir un thème

Senna a huit thèmes de base : `cards` (celui de départ), `light`, `ocean`, `forest`, `sunset`, `lavender`, `terminal` et `contrast`, avec des couleurs très fortes et des textes plus grands. `GraphicThemeManager` donne tous les thèmes que l'utilisateur peut choisir :

```mermaid
flowchart LR
    A[Thèmes de senna<br>GRAPHIC_THEMES] --> M[GraphicThemeManager]
    B[Thèmes d'un mod<br>register_theme] --> M
    C[Thèmes de l'utilisateur<br>un fichier json par thème] --> M
    M -->|apply_theme| F[.senna/graphicTheme.json]
    F --> G[toutes les applications graphiques]
```

```python
from classes.graphics.graphicThemeManager import GraphicThemeManager
from classes.tools.graphicThemeTools.graphicThemeTool import GraphicThemeTool

manager = GraphicThemeManager.create_computer_manager("/home/senna/.senna/graphicThemes")
print(manager.get_themes_names())      # ['cards', 'light', 'ocean', ...]

theme = GraphicThemeTool.create_theme("mon thème", "#102030", "#ff8a3d")   # un fond et une couleur principale : senna calcule les autres
manager.add_theme(theme)                                                     # écrit "mon thème.json"
manager.apply_theme("mon thème", "/home/senna/.senna/graphicTheme.json")     # les applications le prennent à leur prochain démarrage
```

**Sans code** : copie un fichier json dans le dossier des thèmes. Son nom est le nom du thème, et il contient seulement ce qui change. Un fichier `ocean.json` prend la place du thème `ocean` de senna ; efface-le pour retrouver l'original.

**Dans un mod** : `manager.register_theme(theme)` ajoute un thème sans rien écrire sur le disque.

Le gestionnaire crée un event à chaque changement (`GraphicThemeRegistered`, `GraphicThemeUnregistered`, `GraphicThemeApplied`) et une erreur à chaque refus.

### Calculer des couleurs

`GraphicThemeTool` ne garde rien et n'écrit rien :

| Méthode | Elle donne |
|---|---|
| `mix_colors`, `change_brightness` | une couleur entre deux autres, ou plus sombre |
| `get_contrast`, `is_light_color`, `get_readable_color` | si un texte se lit sur une couleur, et la meilleure couleur pour ce texte |
| `create_theme` | un thème complet à partir de deux couleurs |
| `create_night_theme` | le même thème pour la nuit, sur fond noir |
| `get_unreadable_colors` | les textes difficiles à lire d'un thème (`[]` : tout va bien) |

### Lire des photos

`PictureTool` cherche les photos d'un dossier et les lit directement à la bonne taille, dans le bon sens même si le téléphone était tourné. La lecture peut se faire dans un thread, pour ne jamais bloquer la fenêtre :

```python
from classes.tools.qtTools.pictureTool import PictureTool

names = PictureTool.find_pictures("/home/senna/photos")
image = PictureTool.read_picture(PictureTool.get_picture_path("/home/senna/photos", names[0]), 1280, 800)   # dans un thread
picture = PictureTool.create_screen_picture(image)                                                           # dans le thread de la fenêtre
```

## Dessiner vite

Les ombres et les lumières sont lentes à dessiner. Dessine-les une seule fois en mémoire, puis montre l'image :

```python
background = QtTool.create_picture(400, 400, draw_background)   # une seule fois
QtTool.draw_picture(painter, (0, 0, 400, 400), background)      # dans ta méthode draw
```
