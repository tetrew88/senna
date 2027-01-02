# Mode enfant

[Sommaire](../README.md) · [Référence](../reference/classes/mode-enfant.md) · Avant cette page : [Les personnes](personnes.md)

Le mode enfant garde ce qu'un adulte a choisi pour le compte d'un enfant : un accueil simple, un temps d'écran par jour et des heures permises. Chaque limite peut rester coupée.

```mermaid
flowchart LR
    adult["Administrateur"] -->|set_child_mode, give_time| manager["ChildModeManager<br/>.senna/childModes, chiffré"]
    interface["Interface"] -->|count_time| manager
    manager -->|get_refusal_reason| interface
    interface -->|lock_screen| lock["Écran verrouillé"]
```

## Choisir les limites

```python
from classes.childModes.childModeManager import ChildModeManager

manager = ChildModeManager.create_computer_manager(directory)
manager.set_child_mode("lea", {
    "childModeItems": ["application:Minuteur", "page:calendar"],
    "childModeDailyTime": 60,
    "childModeWeekendTime": 120,
    "childModeStartHour": "08:00",
    "childModeEndHour": "20:00"
})
```

| Attribut | Ce que c'est | Sans limite |
| --- | --- | --- |
| `childModeState` | `enabled` ou `disabled` | `disabled` |
| `childModeHomeIsSimple` | l'accueil montre seulement `childModeItems` | `False` |
| `childModeDailyTime` | minutes par jour, du lundi au vendredi | `0` |
| `childModeWeekendTime` | minutes par jour, le weekend | `0` |
| `childModeStartHour`, `childModeEndHour` | heures permises. De `20:00` à `07:00`, c'est la nuit | `""` |

## Compter le temps

```python
manager.count_time("lea", 30)            # régulièrement, quand l'enfant utilise l'écran
manager.get_remaining_time("lea")        # en secondes, -1 sans limite
manager.get_refusal_reason("lea")        # "", "childTime" ou "childHours"
```

Le programme décide quoi faire d'un refus. Une interface verrouille l'écran avec le texte qui correspond : `application.lock_screen(reason)`.

- Le temps est gardé quand la machine redémarre, et repart à zéro chaque jour.
- Reculer l'horloge ne rend pas de temps.

## Donner du temps en plus

`manager.give_time("lea", 15)` donne un quart d'heure à partir de maintenant, même si le temps ou les heures sont finis. Ce temps passe même si l'enfant n'utilise pas l'écran.

## Les events

`ChildModeRegistered`, `ChildModeUpdated`, `ChildModeUnregistered`, `ChildModeTimeFinished` (avec la raison), `ChildModeTimeGiven`, et l'erreur qui correspond. Ils passent par le bus des notifications, voir [Les bus](bus.md).

## Limites

- Les méthodes ne vérifient pas qui les appelle : vérifie avant le droit `USER_RIGHT_MANAGE_USERS`.
- Le temps est compté sur chaque machine : il n'est pas encore partagé entre les Raspberry.
- Les limites concernent senna : un enfant qui utilise directement le bureau de l'ordinateur n'est pas limité.
