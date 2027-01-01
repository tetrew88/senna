# Modifier les actions d'un scénario

[Sommaire](../README.md) · [Référence](../reference/classes/scenarios.md) · Avant cette page : [Éléments graphiques](elements-graphiques.md)

`ScenarioActionsEditor` est une carte qui montre les actions d'un scénario, **dans leur ordre**. On touche une ou plusieurs actions, puis un bouton les enlève, les monte ou les descend.

![Les actions d'un scénario avec le thème de base et avec le mod spaceship](../images/actions-scenario.png)

Elle ne connaît pas la domotique : un scénario de musique ou de film utilise la même carte.

## L'utiliser

```python
from classes.graphics.elements.containers.graphicWindow import GraphicWindow
from classes.graphics.elements.containers.scenarioActionsEditor import ScenarioActionsEditor
from classes.scenarios.scenario import Scenario
from classes.scenarios.scenarioActions.waitScenarioAction import WaitScenarioAction
from classes.scenarios.scenarioManager import ScenarioManager
from classes.storages.elementStorage import ElementStorage
from classes.tools.qtTools.qtTool import QtTool

# un scénario d'essai, gardé dans la mémoire du programme
manager = ScenarioManager(managerName="scenarios", readOnly=False)
manager.open(ElementStorage(readOnly=False))
scenario = Scenario(scenarioName="Soirée", readOnly=False)
manager.add_scenario(scenario)

window = GraphicWindow(windowTitle="Scénario", containerColumns=1, readOnly=False)
editor = ScenarioActionsEditor(elementName="actions", readOnly=False)
editor.set_update_method(manager.update_scenario)
editor.set_create_method(lambda: [WaitScenarioAction(waitScenarioActionDuration=5, readOnly=False)])
editor.set_place_method(window.place_elements)
window.add_element(editor)

if window.open():
    editor.show_scenario(scenario)
    QtTool.run_application()
```

| Méthode | À quoi elle sert |
| --- | --- |
| `show_scenario(scenario)` | choisir le scénario, puis montrer ses changements. Rappelle-la à chaque event du scénario |
| `set_update_method(methode)` | la méthode qui change le scénario : elle reçoit son uuid et `{"scenarioActions": nouvelle liste}` |
| `set_create_method(methode)` | la méthode du bouton « Ajouter à la liste » : elle renvoie les actions à ajouter, ou `[]` si le choix n'est pas complet. Sans elle, pas de bouton |
| `set_text_method(methode)` | la méthode qui donne le texte d'une action, ou `""` si elle ne la connaît pas |
| `set_place_method(methode)` | la méthode appelée quand la carte a besoin de plus de place, par exemple `window.place_elements` |
| `add_actions(actions)` | ajouter des actions sans passer par le bouton |
| `get_chosen_actions()` | les actions choisies par l'utilisateur |

## Ce que fait chaque bouton

| Bouton | Effet |
| --- | --- |
| Ajouter à la liste | les nouvelles actions vont après la dernière action choisie, ou à la fin si rien n'est choisi |
| Enlever | enlève toutes les actions choisies |
| Monter, Descendre | déplace les actions choisies d'une place. Elles gardent leur ordre entre elles |
| Tout choisir, Ne rien choisir | choisit toutes les actions, ou les laisse |

- Chaque changement est enregistré tout de suite, en une seule fois, même pour plusieurs actions.
- Un scénario en cours garde ses actions : la carte est grisée jusqu'à sa fin.
- Au-delà de 20 actions, la liste est rangée par pages. Le choix fait sur une page est gardé sur les autres.
- `show_scenario` peut être appelée depuis n'importe quel thread, par exemple dans `on_event` de ton manager.

## Créer un nouveau scénario

Avec `show_scenario(None)`, la carte garde les actions d'un scénario qui n'existe pas encore :

```python
newScenario = Scenario(scenarioName="Départ", scenarioActions=editor.get_actions(), readOnly=False)

if manager.add_scenario(newScenario):
    # ces actions sont maintenant à lui : la prochaine liste commence vide
    editor.set_new_actions([])
```

## Le texte des actions

La carte montre, dans cet ordre : le texte de ta méthode, sinon le nom de l'action (`scenarioActionName`), sinon son genre. Elle ne montre jamais d'elle-même le contenu d'un ordre, qui peut être un code de porte. Fais pareil dans ta méthode :

```python
def get_action_text(action):
    text = ""

    if isinstance(action, DeviceScenarioAction):
        device = deviceManager.get_device(action.deviceScenarioActionTargetId)

        if device is not None:
            text = f"Commander {device.homeAutomationDeviceName}"

    return text

editor.set_text_method(get_action_text)
```

## Dans un mod

Crée une classe fille avec le même nom, `ScenarioActionsEditor`, et réécris `get_text` pour changer les textes, `get_buttons` pour changer les boutons, ou `get_action_text` pour décrire tes propres actions.
