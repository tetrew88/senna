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
