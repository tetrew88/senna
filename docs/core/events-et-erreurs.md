# Les events et les erreurs

[Sommaire](../README.md) · [Référence : toutes les classes](../reference/README.md#events-et-erreurs)

Un **event** décrit quelque chose qui vient d'arriver : « le programme a planté », « la RAM est presque pleine ». Une **erreur** est un event particulier : elle décrit quelque chose qui a échoué.

senna en contient plus de 4 600, mais il ne faut pas les apprendre : leurs noms suivent toujours la même logique, expliquée ici.

## La famille

```mermaid
%%{init: {"class": {"hideEmptyMembersBox": true}}}%%
classDiagram
    MainClass <|-- Event
    Exception <|-- Event
    Event <|-- UnknownEvent
    Event <|-- Error
    Event <|-- ClassEvent
    Error <|-- ClassError
    ClassEvent <|-- ClassError
    ClassEvent <|-- FileEvent
    ClassEvent <|-- MonitorEvent
    ClassError <|-- FileError
    FileEvent <|-- FileError
    class Event {
        +event : ce qui est arrivé
        +subEvent : une précision
        +eventDatetime
        +eventCode
        +eventLevel : de 0 à 3
        +processed
        +treat() untreat()
    }
    class ClassEvent {
        +targetClassName
        +targetClassUuid
        +set_target_from_instance(objet)
    }
```

- `Event` hérite aussi d'`Exception` : on peut donc le lever avec `raise`, et il se sauvegarde comme tout objet de senna.
- `ClassEvent` ajoute la **cible** : l'objet concerné par l'event.
- Chaque famille (`FileEvent`, `ProcessEvent`...) ajoute les informations de son domaine.

## Créer un event

```python
from classes.events.event import Event

event = Event(event="porte ouverte", subEvent="garage", eventLevel=2, readOnly=False)

print(event.event, "-", event.subEvent)     # porte ouverte - garage
print(event.processed)                      # False

event.treat()                               # ton programme s'en est occupé
print(event.processed)                      # True
```

Avec une cible :

```python
from classes.events.classEvents.classEvent import ClassEvent
from classes.utils.files.file import File

file = File(filePath="README.md")
event = ClassEvent(event="fichier choisi", readOnly=False)
event.set_target_from_instance(file)

print(event.targetClassName)                # File
print(event.targetClassUuid == file.uuid)   # True
```

## Lever et attraper une erreur

```python
from classes.events.errors.error import Error
from classes.events.event import Event

try:
    raise Error(event="lampe introuvable", eventCode=404)
except Error as error:
    print(error.event, error.eventCode)     # lampe introuvable 404

# une erreur est aussi un event
print(isinstance(Error(), Event))           # True
```

Attraper une classe mère attrape toutes ses filles : `except FileError` attrape toutes les erreurs de fichiers.

## Les codes et les niveaux

Les codes ont le même sens que ceux du web.

| Code | Sens | Nom dans `globalValues/errorCodeValues.py` |
| --- | --- | --- |
| 0 | pas de code | |
| 400 | demande incorrecte | `CODE_BAD_REQUEST` |
| 403 | accès refusé | `CODE_ACCESS_DENIED` |
| 404 | introuvable | `CODE_NOT_FOUND` |
| 408 | trop long | `CODE_TIMEOUT` |
| 409 | conflit | `CODE_CONFLICT` |
| 410 | expiré | `CODE_EXPIRED` |
| 415 | format inconnu | `CODE_UNKNOWN_FORMAT` |
| 422 | valeur non conforme | `CODE_NOT_CONFORM` |
| 423 | verrouillé | `CODE_LOCKED` |
| 500 | échec | `CODE_FAILURE` |
| 507 | plus de place | `CODE_INSUFFICIENT_STORAGE` |

`eventLevel` va de 0 (par défaut) à 3 (haut) : 1 est bas, 2 est moyen.

## Comprendre un nom de classe

La plupart des familles ont les mêmes branches. Avec `File`, `Process` ou `Host` à la place de `Class`, le nom garde le même sens.

| Branche | Parle de | Exemples d'events | Exemples d'erreurs |
| --- | --- | --- | --- |
| `...AccessEvents` | lire ou vérifier | `ClassInspected` | `ClassAccessDenied` |
| `...ComparisonEvents` | comparer | `ClassDiffChecked` | `FailedCheckClassDiff` |
| `...LifeCycleEvents` | créer, modifier, expirer | `ClassCreated`, `ClassExpired` | `FailedCloneClass` |
| `...MetadataEvents` | description, identité | `ClassDescriptionUpdated` | `FailedUpdateClassDescription` |
| `...SerializationEvents` | convertir en dict, json, bytes | `ClassSerialized` | `FailedSerializeClass` |
| `...StateEvents` | verrou, activation | `ClassLocked` | `ClassLockedError` |
| `...StorageEvents` | sauvegarder, charger | `ClassSaved` | `FailedSaveClass` |
| `...TagsEvents` | les tags | `ClassTagAdded` | `FailedAddClassTag` |
| `...OperationEvents` | ce que fait ce domaine | `ProcessCrashed`, `HostUnreachable` | `FailedStartProcess` |

```mermaid
flowchart LR
    name["FailedStartProcess"]
    a["Failed : une erreur"]
    b["Start : l'action"]
    c["Process : la famille"]
    name --> a
    name --> b
    name --> c
```

## Retrouver une classe d'event

Deux façons, sans chercher dans les dossiers :

```python
from classes.registries.classRegistry import ClassRegistry

registry = ClassRegistry()

print(registry.search_classes_names("ramalmost"))       # ['RamAlmostFull']
RamAlmostFull = registry.get_class("RamAlmostFull")
print(RamAlmostFull().event)                            # ram almost full
```

Ou dans la [référence](../reference/README.md#events-et-erreurs), qui donne aussi le chemin du fichier à importer.

## Qui crée les events ?

Les outils et les objets (`FileTool`, `File`...) ne créent **pas** d'event eux-mêmes : ils renvoient une valeur. Ce sont les classes actives qui en créent, et ton programme s'il le souhaite.

| Classe | Events créés par son travail |
| --- | --- |
| Tous les moniteurs | démarrage, arrêt, et les échecs du démarrage, de l'arrêt et d'une vérification |
| `ProcessMonitor` | `ProcessRegistered`, `ProcessUnregistered`, `ProcessStarted`, `ProcessStopped`, `ProcessRestarted`, `ProcessCrashed`, `ProcessRefreshed`, `ProcessRestartLimitReached`, `FailedStartProcess`, `FailedStopProcess`, `FailedRestartProcess`, `FailedRefreshProcess` |
| `SystemMonitor` | `ProcessorOverloaded`, `ProcessorLoadNormalized`, `ProcessorOverheated`, `ProcessorTemperatureNormalized`, `RamAlmostFull`, `RamUsageNormalized`, `RamFullError`, `SystemStockageAlmostFull`, `SystemStockageUsageNormalized`, `SystemStockageFullError`, `SystemComponentRemoved` |
| `NetworkMonitor` | `HostRegistered`, `HostUnregistered`, `HostReachable`, `HostUnreachable`, `HostSlow`, `HostResponseNormalized`, `HostDiscovered`, `HostLost`, `FailedCreateHost` |
| `ApplicationMonitor` | `ApplicationDiscovered`, `ApplicationFilesChanged`, `ApplicationRemoved`, `ApplicationAuthorized`, `ApplicationAuthorizationRevoked`, `ApplicationNotAuthorized`, `ApplicationNotFound`, `ApplicationRestartLimitReached`, `FailedAuthorizeApplication`, `ApplicationRegistered`, `ApplicationUnregistered`, `ApplicationStarted`, `ApplicationStopped`, `ApplicationRestarted`, `ApplicationCrashed`, `FailedRegisterApplication`, `FailedStartApplication`, `FailedStopApplication`, `FailedRestartApplication` |
| `ModMonitor` | `ModDiscovered`, `ModFilesChanged`, `ModCrashed`, `ModRemoved` |
| `EventMonitor` | `RepeatedErrorDetected`, `RepeatedErrorEnded`, `EventFloodDetected`, `EventFloodEnded`, `SilentSourceDetected`, `SilentSourceEnded`, `UntreatedErrorDetected`, `UntreatedErrorEnded` |
| `UserMonitor` | `UserLoggedIn`, `UserLoggedOut`, `UserSessionExpired`, `UserLoginPaused`, `UserRegistered`, `UserUnregistered`, `UserCategoryChanged`, `UserPasswordChanged`, `UserPinChanged`, `UserPinRemoved`, `UserActivated`, `UserDisabled` |
| `NetworkServer` | `NetworkServerStarted`, `NetworkServerStopped`, `NetworkServerClientConnected`, `NetworkServerClientDisconnected`, `NetworkServerClientRefused`, et les échecs |
| `NetworkClient` | `NetworkClientStarted`, `NetworkClientStopped`, `NetworkClientConnected`, `NetworkClientDisconnected`, et les échecs |
| `NetworkServer` et `NetworkClient` | `MessageSent`, `MessageReceived`, `MessageRefused`, `MessageTooOld`, `MessageAlreadyReceived`, `InvalidMessageSignature`, `FailedSendMessage`, `FailedReceiveMessage` |
| `Bus`, `EventBus`, `BusManager` | `BusStarted`, `BusStopped`, `BusSubscriberAdded`, `BusSubscriberRemoved`, `BusRegistered`, `BusUnregistered`, `EventHandlerFailed`, `FailedDispatchEvent`, `FailedRouteEvent`, et les échecs |

Les autres classes sont à la disposition de ton programme, pour décrire ce qu'il fait avec le même vocabulaire que senna.

## Le trajet d'un event

```mermaid
flowchart LR
    happen["Quelque chose arrive"] --> create["La classe active crée l'event"]
    create --> log["Il est écrit dans son journal"]
    log --> on["on_event(event)<br/>ton code"]
    on --> react["Afficher, envoyer à une autre machine, agir..."]
```

Si plusieurs classes veulent le même event, publie-le sur un [bus](bus.md) : une ligne dans `on_event`, et chacune s'abonne.

Si ton `on_event` plante, l'erreur est écrite dans le journal, et la surveillance continue.

Pour repérer une erreur qui revient sans arrêt, ou une classe qui ne donne plus d'event, transmets les events à un [`EventMonitor`](surveillance.md#eventmonitor--les-events).

## Écrire son propre event

```python
from classes.events.event import Event


class DoorOpened(Event):
    def __init__(self, event: str = "door opened", eventType: str = "doorEvent", className: str = "DoorOpened", **attributes):
        super().__init__(event=event, eventType=eventType, className=className, **attributes)


opened = DoorOpened(subEvent="garage")
sameEvent = DoorOpened.__init_from_json__(opened.to_json())

print(sameEvent.event, sameEvent.subEvent)      # door opened garage
```

`**attributes` transmet tous les autres attributs à la classe mère. Pour envoyer cet event à une autre machine, il doit être ajouté au [registre](registre.md) des deux programmes.
