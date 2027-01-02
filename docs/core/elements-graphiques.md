# Éléments graphiques

[Sommaire](../README.md) · [Référence](../reference/classes/graphique.md) · Avant cette page : [Interface graphique et tactile](graphique.md)

Un **élément** est une chose que l'on voit dans une fenêtre : un bouton, une jauge, une carte... Tous héritent de `GraphicElement`, et chacun est composé de **morceaux** (texte, icône, fond, bordure...).

![Exemple d'application avec le thème de base](../images/application-graphique.png)

## Les familles

```mermaid
flowchart TD
    element["GraphicElement"]
    element --> part["GraphicPart<br/>les morceaux"]
    element --> input["GraphicInput<br/>ce que l'on touche"]
    element --> display["GraphicDisplay<br/>ce qui montre une information"]
    element --> container["GraphicContainer<br/>ce qui contient d'autres éléments"]
    part --> parts["TextPart, BackgroundPart<br/>CirclePart, ArcPart"]
    parts --> parts2["IconPart, ShadowPart<br/>LightPart, BorderPart<br/>ColorWheelPart, ColorLinePart"]
    input --> inputs["Button, Slider, TextInput"]
    inputs --> inputs2["IconButton, SwitchButton, KeyboardKey<br/>PasswordInput, NumberInput<br/>ColorPicker, ChoiceInput, Curve, CalendarInput"]
    display --> displays["Label, StatusLight<br/>Banner, Gauge"]
    displays --> displays2["AlertBanner<br/>RoundGauge, BarGauge"]
    container --> containers["Card, GraphicWindow, SideBar, LockScreen, VirtualKeyboard, PinPad, TopPanel"]
    containers --> containers2["ElementGrid, ApplicationWidget<br/>PagedWindow, TaskBarWindow, TaskBar"]
    containers2 --> containers3["HomeAutomationDeviceEditor"]
```

| Élément | Ce qu'il fait | Ce que reçoit sa méthode |
| --- | --- | --- |
| `Button`, `IconButton` | un bouton avec un texte, ou avec une icône | le nom du bouton |
| `SwitchButton` | un interrupteur | `True` ou `False` |
| `Slider` | une ligne où l'on choisit une valeur au doigt | la valeur |
| `ChoiceInput` | une liste de [choix](#proposer-des-choix), le choix actuel est en couleur | la valeur du choix |
| `ColorPicker` | une [palette](#choisir-une-couleur) pour choisir une couleur | la couleur : `"#ff8800"` |
| `Curve` | la [courbe](historique.md#montrer-la-courbe) d'une mesure, le doigt montre la valeur d'un moment | le moment choisi, en secondes depuis 1970 |
| `CalendarInput` | un mois, avec un point sous les jours choisis par le programme | le jour choisi, comme `2027-01-05` |
| `TextInput`, `PasswordInput` | un champ de texte, ou de mot de passe | le texte |
| `NumberInput` | un champ pour un nombre, entouré de rouge si le nombre est refusé | le nombre, ou `None` si le champ est vide |
| `Label` | un texte sur une ligne | |
| `StatusLight` | un voyant avec un texte | |
| `Banner`, `AlertBanner` | une bannière : icône, titre, texte | |
| `RoundGauge`, `BarGauge` | une jauge ronde ou horizontale | |
| `Card` | une carte arrondie avec un titre | |
| `ElementGrid` | une carte qui grandit avec le nombre de ses éléments | |
| `ApplicationWidget` | une carte qui montre le widget d'une autre application, voir [Accueil et widgets](accueil.md) | |
| `HomeAutomationDeviceEditor` | une carte avec tous les réglages d'un appareil, voir [Modifier un appareil](modifier-un-appareil.md) | |
| `GraphicWindow` | la fenêtre | |
| `PagedWindow` | une fenêtre avec des pages et une barre d'icônes (`SideBar`) que l'on peut cacher | |
| `TaskBarWindow` | une `PagedWindow` avec une barre des tâches (`TaskBar`), à gauche ou en bas, où l'utilisateur met et déplace ses raccourcis | |
| `LockScreen` | l'écran flouté qui demande le mot de passe, montré avec `window.show_cover(écran)` | |
| `VirtualKeyboard` | le [clavier à l'écran](#le-clavier-à-lécran) d'une machine sans vrai clavier | |
| `PinPad` | dix chiffres pour écrire un code PIN au doigt | |
| `TopPanel` | un volet qui descend du haut de la fenêtre, par exemple pour les notifications. `set_top_panel_method` d'une `PagedWindow` ajoute la petite ligne à tirer |
| `WindowCard` | une fenêtre ouverte, avec son image (`set_picture`) : touchée, on y revient ; glissée vers le haut ou avec sa croix, on la ferme |

## Les icônes

senna contient des icônes vectorielles (Lucide, licence ISC) dans `classes/graphics/icons`. Elles prennent la couleur de l'élément et restent nettes à toutes les tailles :

```python
button.buttonPicturePath = GraphicElement.get_icon_path("lightbulb")
```

## Un exemple complet

```python
from classes.graphics.elements.containers.card import Card
from classes.graphics.elements.containers.graphicWindow import GraphicWindow
from classes.graphics.elements.displays.gauges.roundGauge import RoundGauge
from classes.graphics.elements.inputs.slider import Slider
from classes.tools.qtTools.qtTool import QtTool

gauge = RoundGauge(elementName="gauge", displayText="Intensité", gaugeValue=60, elementRows=4, readOnly=False)
slider = Slider(elementName="slider", sliderValue=60, readOnly=False)


def change_light(value):
    gauge.gaugeValue = value


slider.set_change_method(change_light)

card = Card(elementName="light", cardTitle="Lumière", cardLightColor="accent", containerColumns=1, readOnly=False)
card.add_element(gauge)
card.add_element(slider)

window = GraphicWindow(windowTitle="Maison", windowWidth=400, windowHeight=500, containerColumns=1, readOnly=False)
window.add_element(card)

if window.open():
    QtTool.run_application()
```

Change simplement la valeur (`gauge.gaugeValue = 80`) : l'élément se redessine tout seul, même si c'est un autre thread qui la change.

Un élément qui ne change pas est gardé en mémoire : seul ce qui change est dessiné de nouveau, ce qui reste léger pour un Raspberry.

> N'oublie pas `readOnly=False`, sinon l'élément est verrouillé et ne change jamais.

## Choisir une couleur

`ColorPicker` montre une roue avec toutes les couleurs, une ligne pour la luminosité, et des couleurs toutes prêtes.

![La palette avec le thème de base et avec le mod spaceship](../images/palette.png)

```python
from globalValues import TOUCH_RELEASE
from classes.graphics.elements.containers.graphicWindow import GraphicWindow
from classes.graphics.elements.inputs.colorPicker import ColorPicker
from classes.tools.qtTools.qtTool import QtTool

picker = ColorPicker(elementName="lamp", pickerColor="#ff8800", readOnly=False)
picker.set_change_method(lambda color: print("pendant le mouvement :", color))
picker.set_gesture_method(TOUCH_RELEASE, lambda element: print("couleur choisie :", element.pickerColor))

window = GraphicWindow(windowTitle="Lampe", windowWidth=400, windowHeight=600, containerColumns=1, readOnly=False)
window.add_element(picker)

if window.open():
    QtTool.run_application()
```

| Attribut | Ce qu'il fait |
| --- | --- |
| `pickerColor` | la couleur choisie, toujours écrite `#rrggbb` |
| `pickerHasBrightness` | `False` cache la ligne de luminosité : utile si la lampe a son propre réglage |
| `pickerColors` | les couleurs toutes prêtes. `[]` n'en montre aucune |

- Pour une vraie ampoule, envoie la couleur **à la fin du geste**, avec `TOUCH_RELEASE`. Pendant le mouvement, la couleur change trop souvent pour elle.
- Changer `pickerColor` dans ton programme n'appelle pas ta méthode. Attends que `picker.is_touched()` soit `False`, sinon le rond quitte le doigt.
- Un doigt posé sur la palette ne fait jamais défiler la fenêtre, même dans un navigateur.

Si tu crées un élément où le doigt va dans tous les sens, écris `keepsTouch = True` dans ta classe : il garde le doigt, lui aussi.

## Proposer des choix

`ChoiceInput` montre un bouton par choix. Ta méthode reçoit la **valeur** du choix, pas son nom.

```python
choices = [{"value": 0, "name": "Arrêt"}, {"value": 1, "name": "Clignotant"}]
mode = ChoiceInput(elementName="mode", inputChoices=choices, choiceValue=0, readOnly=False)
mode.set_change_method(lambda value: print("choix :", value))
```

Dans une carte `ElementGrid`, il prend tout seul le nombre de lignes dont il a besoin. Avec `choiceValue=None`, rien n'est choisi.

Pour choisir **plusieurs** lignes, utilise `MultipleChoiceInput` : un second appui enlève la ligne du choix, et ta méthode reçoit la liste des valeurs choisies (`chosenValues`).

## Valider avec la touche Entrée

`set_return_method` relie la touche Entrée de tous les champs d'une carte à une seule méthode, souvent celle du bouton. Appelle-la quand les champs sont déjà dans la carte.

```python
card.add_element(TextInput(elementName="name", inputText="Nom", readOnly=False))
card.add_element(PasswordInput(elementName="password", inputText="Mot de passe", readOnly=False))
card.set_return_method(ask_login)
```

Si un autre champ de la carte est encore vide, Entrée y place d'abord le clavier. Pour un champ seul, `field.set_return_method` donne le champ à ta méthode.

## Placer les éléments

Avec `containerColumns=3`, le conteneur se remplit de gauche à droite sur 3 colonnes, et s'adapte à la taille de la fenêtre. Un élément peut prendre plus de place avec `elementColumns` et `elementRows`.

Pour remplacer beaucoup d'éléments d'un coup, `replace_elements([...])` est plus rapide que `add_element` : tout est placé une seule fois.

Avec `containerColumns=0`, chaque élément choisit sa place, en pixels : `elementArea=[gauche, haut, largeur, hauteur]`. Cette place ne s'adapte pas à l'écran : préfère les colonnes.

## Toutes les tailles d'écran

La fenêtre s'adapte toute seule, du téléphone à l'écran 4K, et aussi quand on la redimensionne ou qu'on tourne une tablette :

| Situation | Ce que fait la fenêtre |
| --- | --- |
| grand écran | les textes, les marges et les boutons grandissent (jusqu'à 3 fois) |
| petit écran | ils rétrécissent un peu, mais restent lisibles |
| colonnes trop étroites | elle utilise moins de colonnes, et les éléments s'élargissent pour boucher les trous |
| lignes trop basses | le contenu dépasse, et on le fait défiler au doigt ou à la molette |

Tu n'as rien à écrire. Pour changer les limites d'une fenêtre, utilise `containerColumnWidth` (largeur minimum d'une colonne) et `containerRowHeight` (hauteur minimum d'une ligne). Avec `containerMaximumRowHeight`, les lignes ne s'étirent pas au-delà d'une hauteur : les éléments restent en haut. Les limites communes sont dans `globalValues/graphicValues.py`.

Si tu crées ton propre élément, demande les tailles avec `GraphicElement.get_theme_size("margin")` ou `GraphicElement.scale(20)` : elles suivent alors l'écran.

## Les gestes

Chaque élément peut aussi recevoir un geste précis. La méthode reçoit l'élément :

```python
from globalValues import TOUCH_LONG_PRESS

card.set_gesture_method(TOUCH_LONG_PRESS, lambda element: print(element.elementName))
```

## Sauvegarder et envoyer

Un élément est une classe de senna comme les autres : `to_dict`, `to_json` et `__init_from_dict__` fonctionnent. Un conteneur emporte tous ses éléments. Une machine peut donc envoyer la description de sa carte, et une autre la dessiner avec son propre thème.

Trois choses ne sont jamais sauvegardées : la fenêtre de Qt, tes méthodes, et le texte d'un `PasswordInput`.

## Créer ton propre élément

Hérite de l'élément le plus proche, et réécris deux méthodes : `create_parts` crée les morceaux, `place_parts` les place et leur donne leurs valeurs.

```python
from classes.graphics.elements.displays.label import Label


class FramedLabel(Label):
    def create_parts(self):
        self.add_part("border", "BorderPart", partIsForced=True)
        Label.create_parts(self)

    def place_parts(self, width, height):
        Label.place_parts(self, width, height)
        self.get_part("border").update({"elementArea": [0, 0, width, height]})
```

## Changer un morceau partout

Les morceaux sont créés **par leur nom**, avec le [registre](registre.md). Si un mod remplace `BorderPart`, la bordure change dans tous les éléments. Le mod d'exemple `examples/mods/spaceship` remplace ainsi le thème et la ligne des jauges :

![La même application avec le mod spaceship](../images/application-graphique-vaisseau.png)

> Une classe déjà héritée ne change pas : remplacer `TextPart` ne change pas `IconPart`, qui en hérite. Il faut remplacer les deux.

## Le clavier à l'écran

Sur un Raspberry Pi avec seulement un écran tactile, il n'y a pas de clavier pour écrire. Une `GraphicApplication` en montre un avec une ligne, dans `create_content` :

```python
self.set_keyboard_mode("auto")              # la disposition de la langue : azerty en français
self.set_keyboard_mode("always", "qwertz")  # toujours, avec une autre disposition
```

| Mode | Quand le clavier s'ouvre |
| --- | --- |
| `auto` | le champ est touché avec le doigt, ou la machine n'a pas de vrai clavier |
| `always` | à chaque champ |
| `never` | jamais, c'est le choix de départ |

- Sur un PC avec un vrai clavier et une souris, le mode `auto` ne montre donc rien. Dès qu'on tape sur un vrai clavier, même à distance (VNC), celui de l'écran se ferme.
- Dans un navigateur, senna ne montre rien : le téléphone ou la tablette a déjà son clavier.
- Le contenu de la fenêtre monte si le champ est caché, et reprend sa place ensuite.
- Garder le doigt sur une lettre montre ses accents, sur la touche d'effacement il continue d'effacer. Deux touches rapides sur la majuscule la gardent.
- Un `NumberInput` montre directement les chiffres.
- Le clavier ne garde jamais ce qui est écrit : chaque lettre va directement dans le champ.

`SystemTool.is_keyboard_available()` dit si un vrai clavier est branché. Un mod peut ajouter sa disposition :

```python
from classes.tools.keyboardTools.keyboardTool import KeyboardTool

KeyboardTool.add_layout("dvorak", {"letters": [["a", "o", "e", "u"], ["shift", "erase", "space", "hide", "return"]]})
```

## Limites

- Un seul doigt est reconnu.
- Quand le contenu dépasse, il n'y a pas de barre de défilement visible.
- La taille des textes est calculée pour la dernière fenêtre redimensionnée : prévois une seule fenêtre par application.
- Le clavier à l'écran reçoit une touche à la fois : deux doigts exactement en même temps n'écrivent qu'une lettre.
- Un texte trop long pour sa place est coupé.
