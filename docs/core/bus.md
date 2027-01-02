# Les bus

[Sommaire](../README.md) · [Référence](../reference/classes/bus.md) · Avant cette page : [Events et erreurs](events-et-erreurs.md)

Sans bus, une classe qui crée un event doit connaître toutes celles que cela intéresse. Avec un **bus**, elle le **publie** une seule fois, et toutes les classes **abonnées** le reçoivent. Les deux côtés ne se connaissent pas : un mod peut s'abonner sans rien changer au reste.

```mermaid
flowchart LR
    users["UserManager"] -->|publie| bus(("Bus"))
    devices["DeviceManager"] -->|publie| bus
    monitor["ProcessMonitor"] -->|publie| bus
    bus -->|ses events| eventMonitor["EventMonitor"]
    bus -->|ses events| notifications["Notifications"]
    bus -->|ses events| mod["Un mod"]
```

| Classe | Rôle |
| --- | --- |
| `BusManager` | tous les bus d'un programme. C'est lui que tu utilises le plus souvent |
| `EventBus` | un bus d'events et d'erreurs |
| `NetworkEventBus` | un bus partagé entre plusieurs Raspberry Pi |
| `BusSubscriber` | un abonné : ce qu'il veut, et ce qu'il fait |
| `Bus` | la mère : elle transporte n'importe quelle classe du core, par exemple des `User` |

## Un premier essai

```python
from globalValues import ERROR_BUS, USER_BUS
from classes.buses.busManager import BusManager
from classes.events.userEvents.userOperationEvents.userLoggedIn import UserLoggedIn

busManager = BusManager.create_core_manager()

busManager.subscribe(USER_BUS, "welcome", lambda event: print("users :", event.event))
busManager.subscribe(ERROR_BUS, "errors", lambda event: print("errors :", event.event))
busManager.start()

print(busManager.publish(UserLoggedIn()))      # ['events', 'users']
busManager.stop()                              # users : user logged in
```

`stop` attend que les abonnés finissent ce qu'ils ont reçu.

Dans tes classes, une seule ligne dans `on_event` suffit :

```python
class MyUserManager(UserManager):
    def on_event(self, event):
        busManager.publish(event)
```

`publish` n'attend jamais le travail des abonnés et ne lève jamais d'exception : tu peux l'appeler de n'importe où.

## Les bus du core

`create_core_manager()` crée ces bus. L'event va tout seul sur chaque bus qui l'accepte.

| Bus | Valeur | Ce qu'il transporte |
| --- | --- | --- |
| `events` | `EVENT_BUS` | tous les events et toutes les erreurs |
| `errors` | `ERROR_BUS` | les erreurs |
| `users` | `USER_BUS` | les comptes et les autorisations |
| `devices` | `DEVICE_BUS` | les appareils, leurs valeurs et les protocoles |
| `domiciles` | `DOMICILE_BUS` | le domicile et ses pièces |
| `scenarios` | `SCENARIO_BUS` | les scénarios et les tâches programmées |
| `applications` | `APPLICATION_BUS` | les applications, les interfaces et les mods |
| `system` | `SYSTEM_BUS` | l'ordinateur et les programmes |
| `network` | `NETWORK_BUS` | le serveur, les clients, les messages et les machines |
| `notifications` | `NOTIFICATION_BUS` | les notifications, les notes, les minuteurs, les sauvegardes et le mode enfant |

Un bus sans abonné ne coûte presque rien. Pour ajouter le tien :

```python
busManager.add_bus(EventBus(busName="music", busClassesNames=["MusicEvent"], readOnly=False))
```

`busClassesNames` contient des noms de classes. Leurs classes filles sont acceptées aussi.

## S'abonner

```python
bus.subscribe("lights", self.show_light, ["HomeAutomationDeviceEvent"], ["kitchen"])
```

| Valeur | Ce que c'est |
| --- | --- |
| `subscriberName` | le nom de l'abonné, unique dans son bus |
| `handler` | la fonction appelée avec l'event |
| `classes` | les classes voulues ou leurs noms, avec leurs filles. Rien : toutes |
| `sourcesNames` | les `sourceName` voulus. Rien : tous |
| `maxWaitingElements` | combien d'events peuvent attendre, 1000 par défaut |

Pour un choix plus fin, hérite de `BusSubscriber` :

```python
class AlertSubscriber(BusSubscriber):
    def is_element_wanted(self, element):
        return BusSubscriber.is_element_wanted(self, element) and element.eventLevel >= 2

    def on_element(self, element):
        print("Alerte :", element.event)


bus.add_subscriber(AlertSubscriber(busSubscriberName="alerts", readOnly=False))
```

## Ce qui protège ton programme

Chaque abonné travaille dans son **propre thread**, avec sa propre file d'attente.

```mermaid
flowchart LR
    publish["publish(event)"] --> bus(("Bus"))
    bus --> q1["file d'attente"] --> s1["abonné rapide"]
    bus --> q2["file d'attente"] --> s2["abonné lent"]
    bus --> q3["file d'attente"] --> s3["abonné qui plante"]
```

- **Un abonné lent** ne retarde personne.
- **Un abonné qui plante** reste abonné, et reçoit les events suivants.
- **Un abonné bloqué** ne remplit pas la mémoire : quand sa file est pleine, les nouveaux events sont perdus, pour lui seulement.
- **Une priorité** plus haute passe devant : un event avec `priority=3` est traité avant ceux qui attendent avec `priority=0`.
- **Le même event publié deux fois** sur un bus n'est donné qu'une fois.

Ta fonction n'est donc pas appelée dans le thread principal. Pour modifier une fenêtre, passe par les outils de l'[interface graphique](graphique.md).

Tous les abonnés reçoivent **le même objet**, pas une copie : lis-le, ne le modifie pas.

## Savoir ce qui se passe

Le bus a son propre `on_event`. Celui du `BusManager` reçoit les events de tous ses bus :

```python
class MyBusManager(BusManager):
    def on_event(self, event):
        print(event.event, event.subEvent)
```

| Event ou erreur | Quand |
| --- | --- |
| `BusStarted`, `BusStopped`, `FailedStartBus`, `FailedStopBus` | démarrage et arrêt |
| `BusSubscriberAdded`, `BusSubscriberRemoved`, `FailedAddBusSubscriber`, `FailedRemoveBusSubscriber` | les abonnés changent |
| `BusRegistered`, `BusUnregistered`, `FailedRegisterBus`, `FailedUnregisterBus` | les bus du `BusManager` changent |
| `EventHandlerFailed` | un abonné a planté (`handlerName` : lequel, `routingReason` : pourquoi) |
| `FailedDispatchEvent` | la file d'un abonné est pleine. Une seule alerte, pas une par event perdu |
| `FailedRouteEvent` | le `is_element_wanted` d'un abonné a planté |

Sur un simple `Bus`, les trois derniers s'appellent `BusSubscriberFailed` et `BusSubscriberOverloaded`.

Pour suivre le trajet de **chaque** event pendant une recherche de panne, crée le bus avec `eventBusIsTraced=True` : tu reçois aussi `EventDispatched`, `EventRouted`, `EventFiltered` et `EventIgnored`. Ne le laisse pas activé, c'est plus lent.

Un bus ne transporte jamais ses propres events ni ceux du routage : il en créerait de nouveaux sans fin.

## Entre plusieurs Raspberry Pi

Un `NetworkEventBus` envoie les events choisis aux autres machines. Tout passe par la machine centrale.

```mermaid
flowchart LR
    engine["homeAutomationEngine<br/>NetworkEventBus"] <-->|NetworkClient| system["homeAutomationSystem<br/>NetworkEventBus"]
    system <-->|NetworkClient| media["homeAutomationMediaSystem<br/>NetworkEventBus"]
```

Sur la machine centrale :

```python
eventBus = NetworkEventBus(busName="shared", networkBusSharedClassesNames=["HomeAutomationDeviceEvent"], readOnly=False)


class HomeServer(NetworkServer):
    def on_message(self, message):
        eventBus.receive_message(message)


server = HomeServer(networkServerName="homeAutomationSystem", networkServerAddress="0.0.0.0", readOnly=False)
server.start(secretKey, ClassRegistry())
eventBus.connect(server)
eventBus.start()
```

Sur les autres, c'est pareil avec un `NetworkClient` à la place du serveur.

- **Rien n'est partagé par défaut** : seules les classes de `networkBusSharedClassesNames` voyagent. Chaque machine a sa propre liste, qui vaut pour l'envoi et pour la réception.
- Un event n'est jamais renvoyé à la machine qui l'a envoyé.
- Les messages restent signés et chiffrés, comme tous ceux du [réseau](reseau.md).

Avec un `BusManager`, deux lignes suffisent pour que les events des autres machines arrivent aussi sur `devices`, `users`... :

```python
busManager.add_bus(eventBus)
eventBus.subscribe("local", busManager.publish)
```

## Limites

- Rien n'est enregistré : un event qui attend est perdu si le programme est coupé.
- Un event destiné à une machine déconnectée à ce moment-là ne lui est pas envoyé plus tard.
- Un event publié avant `start` est refusé.
- Les abonnés ne sont pas sauvegardés avec le bus : ton programme s'abonne à chaque démarrage.
