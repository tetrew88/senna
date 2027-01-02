# Modifier un appareil

[Sommaire](../README.md) · [Référence](../reference/classes/domotique.md) · Avant cette page : [Éléments graphiques](elements-graphiques.md)

`HomeAutomationDeviceEditor` est une carte qui montre **tout ce qu'un appareil sait faire**, avec le bon réglage pour chaque chose. Tu lui donnes l'appareil, elle fait le reste : tu n'écris ni curseur, ni palette, ni interrupteur.

![Les réglages d'une ampoule avec le thème de base et avec le mod spaceship](../images/reglages-appareil.png)

## L'utiliser

```python
from classes.graphics.elements.containers.graphicWindow import GraphicWindow
from classes.graphics.elements.containers.homeAutomationDeviceEditors.homeAutomationDeviceEditor import HomeAutomationDeviceEditor
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.rgbLightControllers.rgbLightBulb import RgbLightBulb
from classes.homeAutomation.homeAutomationManagers.homeAutomationDeviceManager import HomeAutomationDeviceManager
from classes.storages.elementStorage import ElementStorage
from classes.tools.qtTools.qtTool import QtTool

# une ampoule d'essai, gardée dans la mémoire du programme
manager = HomeAutomationDeviceManager(managerName="appareils", readOnly=False)
manager.open(ElementStorage(readOnly=False))
lamp = RgbLightBulb(homeAutomationDeviceName="Plafonnier", readOnly=False)
manager.add_device(lamp)
manager.set_device_reachable(lamp.uuid)

window = GraphicWindow(windowTitle="Appareil", containerColumns=1, readOnly=False)
editor = HomeAutomationDeviceEditor(elementName="device", readOnly=False)
editor.set_request_method(manager.request_value)
editor.set_update_method(manager.update_device)
editor.set_place_method(window.place_elements)
window.add_element(editor)

if window.open():
    editor.show_device(lamp)
    QtTool.run_application()
```

| Méthode | À quoi elle sert |
| --- | --- |
| `show_device(appareil)` | choisir l'appareil, puis montrer ses nouvelles valeurs. Rappelle-la à chaque event de l'appareil |
| `set_request_method(methode)` | la méthode appelée quand une valeur change : elle reçoit l'uuid de l'appareil, la clé et le contenu |
| `set_update_method(methode)` | la méthode appelée quand le nom, la pièce ou le rôle change. Sans elle, ils ne sont pas montrés |
| `set_right_method(methode)` | la méthode qui dit si la personne a un [droit](autorisations.md), par exemple `self.is_allowed` de ton application. Sans elle, tout peut être changé |
| `set_places(pieces)` | les pièces proposées, par exemple `domicile.domicilePlaces` |
| `set_place_method(methode)` | la méthode appelée quand la carte a besoin de plus de place, par exemple `window.place_elements` |

## Le réglage de chaque valeur

| Valeur de l'appareil | Réglage |
| --- | --- |
| oui ou non | `SwitchButton` |
| liste de choix | `ChoiceInput` |
| couleur | `ColorPicker` |
| nombre | `Slider`, avec des boutons − et +. Sans limites connues, ou avec plus de 1000 positions : `NumberInput` |
| texte | `TextInput` |
| valeur secrète | `PasswordInput` : elle n'est jamais affichée |
| valeur seulement lue (mesure, puissance...) | son contenu |

L'interrupteur **Tous les réglages** montre aussi, sous les autres, les attributs de l'appareil (nom, pièce, rôle...) puis ses réglages avancés (`homeAutomationDeviceValueIsAdvanced`). Un appareil Z-Wave peut avoir une centaine de réglages : ils sont alors rangés par pages de 20.

## Comment un ordre part

```mermaid
sequenceDiagram
    participant U as Toi
    participant E as HomeAutomationDeviceEditor
    participant M as HomeAutomationDeviceManager
    participant P as Protocole
    U->>E: bouge le curseur, puis lève le doigt
    E->>M: request_value (un seul ordre)
    M->>P: event ValueRequested
    E-->>U: « 80 % (demandé) »
    P->>M: confirm_value
    M->>E: show_device, appelé par ton programme
    E-->>U: « 80 % »
```

- Rien ne part pendant le mouvement : l'ordre est envoyé quand le doigt se lève, ou avec le bouton « Changer » d'un champ.
- Ce que tu es en train de choisir ou d'écrire n'est jamais remplacé, même si l'appareil donne une nouvelle valeur.
- « refusé » : la valeur n'est pas possible, ou ta méthode a renvoyé `False`. Le texte d'un champ reste, pour le corriger.
- « Ne répond pas » : les valeurs sont grisées, car senna refuse un ordre à un appareil absent. Son nom et sa pièce restent modifiables.
- `show_device` peut être appelée depuis n'importe quel thread, par exemple dans `on_event` de ton manager. Seul ce qui change est redessiné.

## Montrer une seule valeur

`HomeAutomationDeviceValueEditor` est la ligne d'une valeur. Elle s'utilise aussi seule :

```python
line = HomeAutomationDeviceValueEditor(elementName="brightness", readOnly=False)
line.set_request_method(lambda key, content: manager.request_value(lamp.uuid, key, content))
line.show_value(lamp.get_value("brightness"))
```

## Dans un mod

**Ajouter un attribut à ta classe d'appareil** : réécris `get_attributes_values`. Chaque attribut est décrit comme une valeur, et la carte lui trouve son réglage.

```python
class Aquarium(ControllableDevice):
    def get_attributes_values(self, places=None):
        return ControllableDevice.get_attributes_values(self, places) + [self.create_number_attribute("waterVolume", "L")]
```

`create_text_attribute`, `create_number_attribute` et `create_choice_attribute` sont déjà prêtes.

**Changer un réglage ou les textes** : crée une classe fille avec le même nom, `HomeAutomationDeviceValueEditor`, et réécris ce que tu veux.

| Méthode à réécrire | Ce qu'elle choisit |
| --- | --- |
| `get_control_name` | l'élément d'une valeur, par son nom |
| `create_control` | la création de cet élément |
| `get_text`, `get_word` | les textes montrés, pour une autre langue par exemple |
| `get_shown_values` (dans `HomeAutomationDeviceEditor`) | les valeurs montrées et leur ordre |

## Limites

- La carte ne parle jamais à l'appareil : c'est le rôle du manager et du protocole.
- Un texte part avec le bouton « Changer » ou la touche Entrée du clavier. Dans un navigateur, seulement avec le bouton.
