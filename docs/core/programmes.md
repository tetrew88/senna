# Les programmes

[Sommaire](../README.md) · [Référence](../reference/classes/programmes.md)

Un programme en cours s'appelle un **processus** (`Process`). senna sait le lancer, le décrire, l'arrêter, le suspendre, et le retrouver plus tard.

## Les classes

```mermaid
%%{init: {"class": {"hideEmptyMembersBox": true}}}%%
classDiagram
    MainClass <|-- Process
    Process <|-- SennaProcess
    Process <|-- ExternalProcess
    SennaProcess <|-- MainProcess
    SennaProcess <|-- ApplicationProcess
    class Process {
        +processPid : son numéro
        +processName
        +processIsRunning
        +processExitCode
        +start() stop() kill() restart()
        +suspend() resume() wait()
        +refresh()
    }
```

| Classe | Décrit |
| --- | --- |
| `Process` | n'importe quel programme |
| `SennaProcess` | un programme lancé par senna |
| `MainProcess` | le programme qui exécute senna en ce moment |
| `ExternalProcess` | un programme lancé par le système ou par l'utilisateur. senna ne peut pas le relancer |
| `ApplicationProcess` | le programme d'une [application](applications.md) |

## Lancer et arrêter un programme

```python
from classes.tools.processTools.processTool import ProcessTool
from classes.utils.processes.process import Process

# get_python_path : le Python qui exécute senna, sur tous les systèmes
command = [ProcessTool.get_python_path(), "-c", "import time; time.sleep(60)"]
process = Process(processCommand=command, readOnly=False)

print(process.start())                  # True
print(process.processIsRunning)         # True

process.suspend()                       # il reste en mémoire, mais ne fait plus rien
process.resume()

print(process.stop(forceStop=True))     # True
print(process.processIsRunning)         # False
```

La commande est une **liste** : le programme, puis chacun de ses arguments. Les espaces dans un chemin ne posent donc pas de problème.

```mermaid
stateDiagram-v2
    state "Pas lancé" as ready
    state "En cours" as running
    state "Suspendu" as suspended
    state "Terminé" as ended
    [*] --> ready
    ready --> running: start
    running --> suspended: suspend
    suspended --> running: resume
    running --> ended: stop, kill ou fin normale
    ended --> running: start ou restart
```

### Arrêter poliment ou de force

| Méthode | Le programme peut sauvegarder son travail ? |
| --- | --- |
| `stop()` | oui : senna lui demande de s'arrêter, puis attend (10 secondes par défaut) |
| `stop(forceStop=True)` | oui, mais il est arrêté de force s'il n'a pas obéi après ce délai |
| `kill()` | non, il est arrêté tout de suite |

> **Windows** ne sait pas demander poliment à un programme sans fenêtre de s'arrêter. Pour ces programmes, il faut `forceStop=True`. Les [applications](applications.md) n'ont pas ce problème.

### Le code de fin

`processExitCode` vaut `0` si tout s'est bien passé, un autre nombre si le programme a échoué, et `None` si senna ne le connaît pas.

## Retrouver un programme

```python
from classes.tools.processTools.processTool import ProcessTool
from classes.utils.processes.mainProcess import MainProcess
from classes.utils.processes.process import Process

current = MainProcess()
print(current.processName, current.processPid)

for pid in ProcessTool.find_processes_by_name(current.processName):
    process = Process(processPid=pid)
    print(pid, process.processName, process.processMemoryUsage)
```

## Lancé par senna, ou par quelqu'un d'autre ?

senna écrit une petite **marque** dans l'environnement de chaque programme qu'il lance. Il les reconnaît donc même après son propre redémarrage.

```python
from classes.tools.processTools.processTool import ProcessTool
from classes.utils.processes.sennaProcess import SennaProcess

ProcessTool.set_senna_program_name("maison")
pid = ProcessTool.start_process([ProcessTool.get_python_path(), "-c", "import time; time.sleep(60)"])

process = SennaProcess(processPid=pid, readOnly=False)
print(process.sennaProcessStarterName)              # maison
print(pid in ProcessTool.find_senna_processes())    # True
print(pid in ProcessTool.find_external_processes()) # False

process.kill()
```

> La marque est une information, pas une protection : n'importe quel programme peut en écrire une fausse. Ne donne jamais un droit à un programme à cause d'elle.

## Les protections

- senna lui-même et le cœur du système d'exploitation ne sont **jamais** arrêtés ni suspendus (`processIsProtected`).
- L'ordinateur redonne le numéro d'un programme terminé à un nouveau programme. senna garde aussi une **identité** (`processIdentity`) : il ne confond pas les deux.
- La commande d'un programme n'est jamais écrite dans un event, un journal ou `to_dict` : elle peut contenir un mot de passe.

## Relancer un programme qui plante

C'est le travail du [`ProcessMonitor`](surveillance.md#processmonitor--les-programmes).
