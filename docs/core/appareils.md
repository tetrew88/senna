# Les appareils

[Sommaire](../README.md) · [Référence](../reference/classes/domotique.md) · Après cette page : [Modifier un appareil](modifier-un-appareil.md)

Chaque appareil de la maison a sa classe. Elle dit **ce qu'il sait faire** : ses valeurs (allumé, position, température...), et des méthodes simples pour les lire ou les demander.

```mermaid
flowchart TD
    d["HomeAutomationDevice"] --> s["Sensor<br/>capteurs, télécommandes"]
    d --> c["ControllableDevice"]
    c --> o["OnOffControllableDevice"]
    o --> sw["Switch, Relay, Plug"]
    o --> l["LightController<br/>ampoules, rubans LED"]
    o --> si["SirenController"]
    c --> v["CoverController"]
    c --> k["LockController"]
    c --> t["ThermostatController"]
    c --> va["ValveController"]
```

## Prise, volet, serrure, thermostat, vanne, sirène

![Les six appareils dans leur carte de réglages](../images/nouveaux-appareils.png)

| Classe | Ses valeurs | Ses méthodes | Son rôle |
| --- | --- | --- | --- |
| `Plug` | `on`, `power`, `energy` | `turn_on`, `turn_off`, `toggle`, `get_power`, `get_energy` | `socket` |
| `CoverController` | `position` (0 % fermé, 100 % ouvert), `movement` | `open_cover`, `close_cover`, `stop_cover`, `set_position` | `shutter`, ou `gateOpening` pour un portail ou une porte de garage |
| `LockController` | `doorLocked`, `jammed` | `lock_door`, `unlock_door`, `is_door_locked`, `is_jammed` | `locking` |
| `ThermostatController` | `wantedTemperature`, `thermostatMode`, `temperature`, `heating` | `set_wanted_temperature`, `set_mode`, `get_temperature`, `is_heating` | `heating` |
| `ValveController` | `valveOpen` | `open_valve`, `close_valve`, `is_open` | aucun : c'est toi qui le choisis |
| `SirenController` | `on`, `volume` | `turn_on`, `turn_off`, `set_volume` | `alarm` |

Un vrai appareil n'a pas toujours toutes ces valeurs. Enlève celles qui manquent, par exemple `plug.remove_value("energy")`.

## Les utiliser

```python
from classes.homeAutomation.homeAutomationDevices.controllableDevices.coverControllers.coverController import CoverController
from classes.homeAutomation.homeAutomationManagers.homeAutomationDeviceManager import HomeAutomationDeviceManager
from classes.storages.elementStorage import ElementStorage

# un volet d'essai, gardé dans la mémoire du programme
manager = HomeAutomationDeviceManager(managerName="appareils", readOnly=False)
manager.on_event = lambda event: print(type(event).__name__)
manager.open(ElementStorage(readOnly=False))
shutter = CoverController(homeAutomationDeviceName="Volet", coverType="shutter", readOnly=False)
manager.add_device(shutter)
manager.set_device_reachable(shutter.uuid)

# tu demandes, puis le protocole confirme ce que l'appareil a fait
manager.request_value(shutter.uuid, "position", 100)
manager.confirm_value(shutter.uuid, "position", 100)
print(shutter.is_open())
```

Avec un manager, passe toujours par `request_value` : il vérifie que l'appareil répond et il prévient le protocole. Les méthodes de l'appareil (`open_cover`...) préparent la même demande, sans rien vérifier ni prévenir.

## Leurs events

En plus de l'event de la valeur, le manager envoie un event plus parlant :

| Event | Quand |
| --- | --- |
| `HomeAutomationDeviceTurnedOn`, `HomeAutomationDeviceTurnedOff` | une prise ou une sirène change |
| `HomeAutomationDeviceOpened`, `HomeAutomationDeviceClosed` | un volet n'est plus fermé, ou l'est complètement ; une vanne s'ouvre ou se ferme |
| `HomeAutomationDeviceDoorLocked`, `HomeAutomationDeviceDoorUnlocked` | une porte est verrouillée ou déverrouillée |
| `HomeAutomationDeviceLockJammed` | une serrure est bloquée : la porte n'est peut-être pas verrouillée |
| `HomeAutomationDeviceHeatingStarted`, `HomeAutomationDeviceHeatingEnded` | un thermostat commence ou finit de chauffer |

## La température voulue d'une pièce

```python
manager.set_place_wanted_temperature(room.placeId, 19.5)
manager.get_place_wanted_temperature(room.placeId)
```

- La demande part vers **tous les thermostats de la pièce**. Rien n'est copié dans la pièce : ce sont les thermostats qui gardent leur température.
- Le résultat est `None` si la pièce n'a pas de thermostat, ou s'il n'a pas encore répondu.
- Un thermostat mesure aussi la température de sa pièce, et une prise ajoute sa consommation à la sienne : voir `get_place_measures`.

## Sécurité

- **Serrure** : `lock()` et `unlock()` protègent la classe contre les modifications, ils ne touchent pas à la porte. Pour la porte : `lock_door()` et `unlock_door()`.
- **Portail et porte de garage** : ils n'ont pas le rôle d'un volet. « Ouvrir tous les volets » ne les ouvre donc pas. Le rôle suit `coverType`, sauf si tu en choisis un autre.
- **Volet arrêté** : `stop_cover` oublie la position demandée avant, pour que le volet ne reparte pas.
- **Sirène** : `sirenMaximumDuration` est une information. C'est le programme qui contrôle la sirène qui doit l'éteindre.
- Un ordre n'est jamais enregistré : une vieille demande n'ouvre pas une porte après un redémarrage.
- **Qui peut commander** : chaque appareil demande un droit, voir [Autorisations](autorisations.md#les-appareils-et-les-scénarios).

## Dans un mod

```python
class GarageDoor(CoverController):
    @staticmethod
    def create_basic_values():
        return CoverController.create_basic_values() + [HomeAutomationDeviceBooleanValue(homeAutomationDeviceValueKey="light", homeAutomationDeviceValueIsWritable=True, readOnly=False)]
```
