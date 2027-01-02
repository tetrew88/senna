# La surveillance : les moniteurs

[Sommaire](../README.md) · [Référence](../reference/classes/surveillance.md)

Un moniteur vérifie quelque chose à intervalles réguliers, **en arrière-plan** : ton programme continue pendant ce temps. Quand quelque chose change, il l'écrit dans son journal et appelle `on_event`.

```mermaid
%%{init: {"class": {"hideEmptyMembersBox": true}}}%%
classDiagram
    MainClass <|-- Monitor
    Monitor <|-- ProcessMonitor
    Monitor <|-- SystemMonitor
    Monitor <|-- NetworkMonitor
    Monitor <|-- ModMonitor
    Monitor <|-- EventMonitor
    Monitor <|-- UserMonitor
    ProcessMonitor <|-- ApplicationMonitor
    ProcessMonitor <|-- InterfaceMonitor
    class Monitor {
        +monitorName
        +monitorInterval : en secondes
        +logFilePath
        +monitorIsRunning
        +start() stop() wait() check()
        +on_event(event)
    }
```

| Moniteur | Surveille | Agit ? |
| --- | --- | --- |
| `ProcessMonitor` | des programmes | oui : il relance ceux qui plantent |
| `SystemMonitor` | l'ordinateur | non : il prévient |
| `NetworkMonitor` | des machines du réseau | non : il prévient |
| `ApplicationMonitor` | les applications des utilisateurs | oui : il lance et relance celles qui sont autorisées |
| `InterfaceMonitor` | le programme d'une [interface](interfaces.md) | oui : il la rouvre, puis ouvre celle de secours |
| `ModMonitor` | les mods d'un `ModManager` | non : il prévient |
| `EventMonitor` | les events des autres classes | non : il prévient |
| `UserMonitor` | les comptes d'un `UserManager` | non : il prévient |

## La vie d'un moniteur

```mermaid
flowchart TD
    start["start()"] --> check["Vérification"]
    check --> change{"Quelque chose<br/>a changé ?"}
    change -->|oui| event["Écrit dans le journal,<br/>puis on_event"]
    change -->|non| wait
    event --> wait["Attend monitorInterval secondes"]
    wait --> asked{"stop() demandé ?"}
    asked -->|non| check
    asked -->|oui| finish["Fin"]
```

| Méthode | Effet |
| --- | --- |
| `start()` | démarre. La première vérification est immédiate |
| `stop()` | arrête, après la fin de la vérification en cours |
| `wait(durée)` | ton programme attend. Sans durée, il attend sans fin |
| `check()` | fait une seule vérification tout de suite, même sans `start()` |
| `get_log_file()` | donne le journal, sous la forme d'un `LogFile` |

Trois choses à retenir :

- il faut `readOnly=False`, sinon `start()` renvoie `False` ;
- le moniteur s'arrête avec ton programme : termine par `monitor.wait()` si le programme n'a rien d'autre à faire ;
- `on_event` est appelé **pendant** la vérification : un travail long retarde les suivantes.

## ProcessMonitor : les programmes

```python
from classes.monitors.processMonitor import ProcessMonitor
from classes.tools.processTools.processTool import ProcessTool
from classes.utils.processes.process import Process

command = [ProcessTool.get_python_path(), "-c", "import time; time.sleep(60)"]
process = Process(processCommand=command, readOnly=False)

monitor = ProcessMonitor(monitorName="programmes", monitorInterval=1, logFilePath="logs/programmes.log", readOnly=False)
monitor.add_process("horloge", process)
monitor.start()

monitor.wait(3)
print(monitor.get_process_state("horloge"))         # running

monitor.stop_process("horloge", forceStop=True)     # il ne sera pas relancé
print(monitor.get_process_state("horloge"))         # stopped
monitor.stop()
```

> Pour arrêter un programme surveillé, utilise `monitor.stop_process(nom)`. Si tu arrêtes le programme d'une autre façon, le moniteur croit qu'il a planté et le relance.

```mermaid
flowchart LR
    waiting["waiting<br/>en attente"]
    running["running<br/>en cours"]
    crashed["crashed<br/>planté"]
    stopped["stopped<br/>arrêté"]
    abandoned["abandoned<br/>abandonné"]
    waiting -->|"lancé ou retrouvé"| running
    running -->|"fin normale<br/>ou stop_process"| stopped
    running -->|"relance impossible"| crashed
    running -->|"trop de plantages"| abandoned
```

Un programme `crashed` est relancé à la vérification suivante. Un programme `stopped` ou `abandoned` ne repart que si tu appelles `start_process(nom)`.

- Un programme est abandonné après **5 relances en 10 minutes** : il plante sûrement à chaque fois. Les deux nombres se règlent avec `maxProcessRestarts` et `processRestartPeriod`.
- Quand le moniteur s'arrête, les programmes **continuent**. Au prochain démarrage, il les retrouve grâce à leur commande, sans les lancer en double.

## ApplicationMonitor : les applications

`ApplicationMonitor` est un `ProcessMonitor` qui connaît les [applications](applications.md) d'un dossier. Il lance avec senna celles dont la fiche contient `"startsWithSenna": true`, relance celles qui plantent, et signale les nouvelles et celles dont un fichier a changé. Il ne lance **jamais** une application que l'utilisateur n'a pas autorisée.

```python
from classes.events.applicationEvents.applicationOperationEvents.applicationDiscovered import ApplicationDiscovered
from classes.events.applicationEvents.applicationOperationEvents.applicationFilesChanged import ApplicationFilesChanged
from classes.monitors.applicationMonitor import ApplicationMonitor


class MyMonitor(ApplicationMonitor):
    def on_event(self, event):
        if isinstance(event, (ApplicationDiscovered, ApplicationFilesChanged)):
            print(event.targetApplicationName, "attend ton autorisation")


monitor = MyMonitor(monitorName="applications", applicationsDirectory="applications", logFilePath="logs/applications.log", readOnly=False)
monitor.start()
monitor.wait(2)

for name in monitor.get_unauthorized_applications():
    application = monitor.get_application(name)
    checksum = application.applicationChecksum          # l'empreinte de ce que l'utilisateur voit
    print(name, application.applicationVersion, ":", application.applicationDescription)

    if input("Autoriser cette application ? (oui/non) ") == "oui":
        monitor.authorize_application(name, checksum)

monitor.wait()
```

> Lis l'empreinte **avant** de poser la question. Le moniteur relit les fichiers qui changent : si l'un d'eux change pendant que l'utilisateur réfléchit, l'autorisation est refusée, car il n'a pas vu ce nouveau contenu.

```mermaid
flowchart TD
    found["Application trouvée"] --> ok{"Autorisée ?"}
    ok -->|non| signal["Signalée une fois<br/>par contenu, elle attend l'utilisateur"]
    signal -->|"authorize_application"| ok
    ok -->|oui| starts{"startsWithSenna,<br/>ou déjà en cours ?"}
    starts -->|non| ready["Prête : start_application(nom)"]
    starts -->|oui| running["En cours et surveillée"]
    ready --> running
    running -->|plantage| files{"Ses fichiers sont-ils<br/>toujours autorisés ?"}
    files -->|oui| running
    files -->|non| signal
    running -->|"trop de plantages"| abandoned["Abandonnée"]
    abandoned -->|"fichiers corrigés<br/>puis autorisés"| running
```

| Méthode | Effet |
| --- | --- |
| `get_application_names()`, `get_application(nom)` | les applications connues |
| `get_unauthorized_applications()` | celles à montrer à l'utilisateur |
| `authorize_application(nom, empreinte)` | garde l'accord de l'utilisateur |
| `revoke_application_authorization(nom)` | retire l'accord. L'application en cours continue, mais ne sera plus relancée |
| `start_application(nom)` | lance. Si elle n'est pas autorisée, elle sera lancée dès qu'elle le sera |
| `stop_application(nom)` | arrête : le moniteur ne la relance pas |
| `restart_application(nom)` | arrête puis relance |

- Une application en cours dont les fichiers changent **continue** avec son ancien code. Elle ne sera relancée qu'après une nouvelle autorisation.
- Les deux limites des relances sont celles du `ProcessMonitor`.
- Quand senna s'arrête, les applications continuent. Au prochain démarrage, elles sont retrouvées, pas lancées en double.
- Deux applications ne peuvent pas avoir le même nom : la seconde est refusée, avec l'event `FailedRegisterApplication`.

## ModMonitor : les mods

Un [`ModManager`](mods.md) ne cherche les mods que quand tu le demandes. `ModMonitor` le fait pour lui pendant que senna travaille, et prévient. Il n'autorise, n'active et ne désactive **jamais** un mod : c'est l'utilisateur qui décide.

```python
from classes.mods.modManager import ModManager
from classes.monitors.modMonitor import ModMonitor


class MyMonitor(ModMonitor):
    def on_event(self, event):
        print(self.get_event_text(event))


manager = ModManager(modsDirectory="mods", readOnly=False)
manager.find_mods()
manager.enable_mods()

monitor = MyMonitor(monitorName="mods", logFilePath="logs/surveillance-mods.log", readOnly=False)
monitor.set_mod_manager(manager)
monitor.start()
monitor.wait(2)

print("à montrer à l'utilisateur :", monitor.get_unauthorized_mods())
monitor.stop()
```

| Event | Quand |
| --- | --- |
| `ModDiscovered` | un nouveau mod, jamais autorisé. De nouveau si ses fichiers changent avant ton accord |
| `ModFilesChanged` | un fichier n'est plus celui que l'utilisateur a autorisé. De nouveau à chaque nouveau contenu |
| `ModCrashed` | un mod a planté. Il reste désactivé jusqu'à `manager.enable_mod(nom)` |
| `ModRemoved` | le dossier du mod n'existe plus |

- Un mod travaille **dans** senna : on ne peut ni mesurer sa mémoire, ni arrêter un mod bloqué. Pour cela, écris une application.
- Un mod activé dont les fichiers changent continue avec son ancien code. Désactive-le, attends la vérification suivante, puis autorise-le et active-le.
- Avec un moniteur, donne l'empreinte montrée à l'utilisateur : `manager.authorize_mod(nom, empreinte)`. Elle est dans `manager.get_mod(nom).modChecksum`.
- Le `on_event` du **manager** ne doit pas appeler le moniteur : chacun pourrait attendre l'autre sans fin.

## UserMonitor : les comptes

`UserMonitor` suit les [comptes](utilisateurs.md) : qui est connecté, les connexions, les mots de passe faux répétés, les comptes ajoutés ou modifiés. Il lit seulement. Il ne ferme jamais une session et ne bloque jamais un compte : c'est l'administrateur qui décide.

```python
from classes.events.errors.userErrors.userOperationErrors.userLoginPaused import UserLoginPaused
from classes.monitors.userMonitor import UserMonitor


class MyMonitor(UserMonitor):
    def on_event(self, event):
        if isinstance(event, UserLoginPaused):
            print("quelqu'un essaie des mots de passe :", self.get_event_text(event))


monitor = MyMonitor(monitorName="users", logFilePath="logs/surveillance-comptes.log", readOnly=False)
monitor.set_user_manager(manager)   # le UserManager de la machine qui garde les comptes
monitor.start()

print(monitor.get_connected_users())   # par exemple ["lea", "tetrew"]
```

| Event | Quand |
| --- | --- |
| `UserLoggedIn`, `UserLoggedOut` | une session s'ouvre, ou se ferme (déconnexion, nouveau mot de passe, compte désactivé) |
| `UserSessionExpired` | une session est arrivée à sa fin |
| `UserLoginPaused` | trop de mots de passe faux : une pause commence, ou s'allonge |
| `UserRegistered`, `UserUnregistered` | un compte est ajouté, ou supprimé |
| `UserCategoryChanged`, `UserPasswordChanged` | la catégorie ou le mot de passe a changé |
| `UserPinChanged`, `UserPinRemoved` | le code PIN a été choisi ou enlevé |
| `UserRightsChanged` | un [droit](autorisations.md) a changé pour une personne |
| `UserActivated`, `UserDisabled` | un compte est réactivé, ou désactivé |

- La première vérification apprend les comptes et les sessions, sans rien signaler.
- Il voit aussi ce que fait un autre programme de la même machine, par exemple l'accueil dans le navigateur. Les mots de passe faux, eux, sont comptés par chaque `UserManager` : donne au moniteur celui qui reçoit les connexions.
- Une session ouverte puis fermée entre deux vérifications n'est pas vue. Le `on_event` du `UserManager` la reçoit toujours.
- « Connecté » veut dire qu'une session est ouverte. Avec **Rester connecté**, la personne le reste quand sa fenêtre est fermée.
- Aucun event ne contient un mot de passe ou une adresse. Un nom qui n'est pas celui d'un compte n'est pas donné non plus : certaines personnes tapent leur mot de passe à la place de leur nom.
- Le `on_event` du **UserManager** ne doit pas appeler le moniteur : chacun pourrait attendre l'autre sans fin.

## SystemMonitor : l'ordinateur

| Alerte | Commence | Se termine |
| --- | --- | --- |
| Processeur surchargé | plus de 90 % pendant 60 secondes | moins de 80 % |
| Processeur trop chaud | plus de 75 °C | moins de 70 °C |
| RAM presque pleine | plus de 90 % | moins de 85 % |
| RAM pleine | plus de 99 % | avec l'alerte précédente |
| Disque presque plein | plus de 90 % | moins de 85 % |
| Disque plein | plus de 99 % | avec l'alerte précédente |

Il y a **deux limites** par alerte. Avec une seule, une valeur qui bouge entre 89 % et 91 % donnerait une alerte à chaque vérification.

```mermaid
flowchart LR
    normal(["Tout va bien"]) -->|au-dessus de 90 %| alert(["Alerte en cours"])
    alert -->|en dessous de 85 %| normal
    normal -.->|"RamAlmostFull, une seule fois"| you["on_event"]
    alert -.->|"RamUsageNormalized, une seule fois"| you
```

Toutes les limites se règlent :

```python
from classes.monitors.systemMonitor import SystemMonitor

monitor = SystemMonitor(monitorName="raspberry", stockageUsageLimit=95, processorTemperatureLimit=70, processorTemperatureNormalLimit=65, readOnly=False)
monitor.check()

print(monitor.get_alerts())                                 # les alertes en cours
print(monitor.get_system().systemComponents["ram"].stockageUsagePercentage)
```

La valeur `100` désactive une alerte d'usage. `SystemMonitor` ne supprime aucun fichier et n'arrête aucun programme.

## NetworkMonitor : les machines

Une machine surveillée n'a pas besoin de senna : une box, un NAS, une imprimante conviennent. Il faut son adresse et le port d'un de ses programmes.

```python
from classes.monitors.networkMonitor import NetworkMonitor
from classes.events.hostEvents.hostStateEvents.hostUnreachable import HostUnreachable


class MyMonitor(NetworkMonitor):
    def on_event(self, event):
        if isinstance(event, HostUnreachable):
            print(event.targetHostName, "ne répond plus")


monitor = MyMonitor(monitorName="réseau", hostTimeout=1, readOnly=False)
monitor.add_host("box", "192.168.1.1", 80)
monitor.check()
print(monitor.get_host_state("box"))
```

| État | Sens |
| --- | --- |
| `unknown` | ajoutée, elle n'a pas encore répondu |
| `reachable` | elle répond |
| `slow` | elle répond, mais lentement (plus de 0,5 seconde) |
| `unreachable` | elle ne répond plus |

- L'alerte commence après **3 vérifications** de suite sans réponse : une seule réponse perdue est normale.
- Une machine qui **refuse** la connexion est allumée : elle compte comme une réponse.
- L'adresse n'est jamais écrite dans les events ou le journal : seulement le nom que tu as choisi.

### La liste des machines du réseau

`start_discovery` tient à jour la liste de toutes les machines trouvées, sans que tu les ajoutes.

```python
from classes.monitors.networkMonitor import NetworkMonitor
from classes.tools.timeTools.timeTool import TimeTool

monitor = NetworkMonitor(monitorName="découverte", readOnly=False)
monitor.start_discovery()               # avec une clé secrète, il reconnaît aussi les programmes senna

TimeTool.wait(10)                       # le temps de trouver les machines

for host in monitor.get_discovered_hosts():
    print(host.className, host.hostName)

monitor.stop_discovery()
```

L'event `HostDiscovered` arrive quand une machine apparaît, et `HostLost` quand elle disparaît. Le fonctionnement de la recherche est expliqué dans la page [Réseau](reseau.md#trouver-les-machines-toutes-seules).

## EventMonitor : les events

Les autres moniteurs surveillent des programmes, des machines ou des mods. `EventMonitor` surveille leurs **events** : tu les lui transmets, il les compte et signale ce qui n'est pas normal. Il ne modifie et ne bloque **jamais** un event.

```python
from classes.events.errors.error import Error
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.repeatedErrorDetected import RepeatedErrorDetected
from classes.monitors.eventMonitor import EventMonitor
from classes.monitors.networkMonitor import NetworkMonitor


class MyEventMonitor(EventMonitor):
    def on_event(self, event):
        if isinstance(event, RepeatedErrorDetected):
            print(event.alertEventName, "revient sans arrêt, source :", event.alertSourceName)


eventMonitor = MyEventMonitor(monitorName="events", maxRepeatedErrors=3, readOnly=False)


class MyNetworkMonitor(NetworkMonitor):
    def on_event(self, event):
        eventMonitor.receive_event(event)       # une ligne dans chaque classe à suivre


networkMonitor = MyNetworkMonitor(monitorName="réseau", sourceName="réseau", readOnly=False)

# pour essayer sans attendre une vraie panne
for number in range(3):
    networkMonitor.emit_event(Error(sourceName="réseau"))

eventMonitor.check()                            # Error revient sans arrêt, source : réseau
print(eventMonitor.get_event_counts())          # {'Error': 3}
print(list(eventMonitor.get_alerts()))          # ['repeatedError: Error: réseau']
```

> Donne un `sourceName` différent à chaque classe suivie. Sinon elles ont toutes le même, et tu ne sais pas d'où vient le problème.

```mermaid
flowchart LR
    network["NetworkMonitor"] -->|on_event| receive
    process["ProcessMonitor"] -->|on_event| receive
    server["NetworkServer"] -->|on_event| receive
    receive["receive_event<br/>compte l'event"] --> check["Vérification suivante"]
    check -->|"rien d'anormal"| silence["Aucun event"]
    check -->|"début ou fin d'une alerte"| alert["Journal, puis on_event<br/>de l'EventMonitor"]
```

| Alerte | Commence | Se termine | Réglages |
| --- | --- | --- | --- |
| `RepeatedErrorDetected` | la même erreur de la même source arrive 5 fois en 10 minutes | 10 minutes sans cette erreur | `maxRepeatedErrors`, `repeatedErrorPeriod` |
| `EventFloodDetected` | une source donne 300 events en 1 minute | moins de la moitié | `maxSourceEvents`, `sourceEventPeriod` |
| `SilentSourceDetected` | une source de `watch_source` ne donne plus d'event | elle en donne un | `watch_source(nom, durée)` |
| `UntreatedErrorDetected` | une erreur attend `treat()` depuis trop longtemps | toutes sont traitées | `untreatedErrorDelay` |

La fin d'une alerte a son propre event : `RepeatedErrorEnded`, `EventFloodEnded`, `SilentSourceEnded`, `UntreatedErrorEnded`. La valeur `0` désactive `maxRepeatedErrors`, `maxSourceEvents` et `untreatedErrorDelay`. Ce dernier est **désactivé au départ**, car senna n'appelle pas `treat()` lui-même : active-le si ton programme le fait.

| Méthode | Effet |
| --- | --- |
| `receive_event(event)` | transmet un event. Renvoie `False` s'il est ignoré |
| `watch_source(nom, durée)`, `unwatch_source(nom)` | prévient, ou non, quand cette source se tait |
| `get_alerts()` | les alertes en cours |
| `get_event_counts()`, `get_source_counts()` | le nombre d'events par classe, par source |
| `get_untreated_errors()` | les erreurs à traiter |
| `reset_counts()` | remet les compteurs à zéro |

- Une « erreur » est une `Error`, un plantage (`ProcessCrashed`, `ApplicationCrashed`, `ModCrashed`), ou un event de niveau 2 ou 3 comme `HostUnreachable`. Pour changer cette règle, réécris `is_error`.
- Les events de routage et ceux des `EventMonitor` sont toujours ignorés : sinon deux moniteurs qui se suivent ne s'arrêteraient jamais. Pour en ignorer d'autres, réécris `is_event_ignored`.
- `receive_event` n'attend jamais : tu peux l'appeler depuis n'importe quel `on_event`.
- Le texte des events n'est jamais écrit dans le journal ou dans une alerte : seulement le nom de leur classe, leur source et leur nombre.

## Créer son propre moniteur

Il suffit de réécrire `execute_check`. Elle renvoie `True` si tout va bien.

```python
from classes.events.event import Event
from classes.monitors.monitor import Monitor
from classes.tools.fileTools.fileTool import FileTool


class FileMonitor(Monitor):
    def execute_check(self):
        isPresent = FileTool.file_exists("important.txt")

        if isPresent == False:
            self.emit_event(Event(event="fichier disparu", subEvent="important.txt"))

        return isPresent

    def on_event(self, event):
        print(event.event, event.subEvent)


monitor = FileMonitor(monitorName="fichier", readOnly=False)
print(monitor.check())
```
