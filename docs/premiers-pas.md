# Premiers pas

[Sommaire](README.md) · Avant : [Installation](installation.md)

Cette page construit un petit programme qui surveille l'ordinateur. Elle montre les idées que l'on retrouve partout dans senna. Écris les exemples dans un fichier placé à la racine du dossier de senna, par exemple `essai.py`.

## 1. Créer un objet

Tous les objets de senna se créent de la même façon : le nom de la classe, puis ses attributs **avec leur nom**.

```python
from classes.events.event import Event

event = Event(event="porte ouverte", subEvent="garage")

print(event.event)              # porte ouverte
print(event.subEvent)           # garage
print(event.strEventDatetime)   # la date, écrite en français
```

## 2. Déverrouiller un objet

Un objet de senna est **verrouillé** à sa création : personne ne peut le modifier par erreur. Pour pouvoir le modifier, il faut le demander avec `readOnly=False`.

```python
from classes.events.event import Event

lockedEvent = Event(event="porte ouverte")

try:
    lockedEvent.subEvent = "garage"
except PermissionError:
    print("cet objet est verrouillé")

event = Event(event="porte ouverte", readOnly=False)
event.subEvent = "garage"
print(event.subEvent)           # garage
```

> C'est l'oubli le plus fréquent. Un moniteur, un serveur ou une application créés sans `readOnly=False` refusent de démarrer : leur méthode `start` renvoie `False`.

## 3. Lire la réponse d'une méthode

Les méthodes de senna évitent de lever des exceptions. Elles **renvoient une valeur** qui dit si tout s'est bien passé.

```python
from classes.tools.fileTools.fileTool import FileTool

if FileTool.write_file("essai.txt", "bonjour"):
    print(FileTool.read_file("essai.txt"))      # bonjour
else:
    print("le fichier n'a pas pu être écrit")

print(FileTool.file_exists("inconnu.txt"))      # False
print(FileTool.delete_file("essai.txt"))        # True
```

## 4. Sauvegarder un objet

Tous les objets peuvent devenir un dictionnaire, du json ou des octets, puis redevenir le même objet.

```python
from classes.events.event import Event

event = Event(event="porte ouverte", subEvent="garage")

text = event.to_json()
sameEvent = Event.__init_from_json__(text)

print(sameEvent == event)       # True
```

## 5. Réagir à ce qui se passe

Voici le vrai programme : il surveille l'ordinateur et affiche un message quand la mémoire est presque pleine. On écrit une **classe fille** de `SystemMonitor`, et on réécrit sa méthode `on_event`.

```python
from classes.monitors.systemMonitor import SystemMonitor
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramAlmostFull import RamAlmostFull


class MyMonitor(SystemMonitor):
    def on_event(self, event):
        if isinstance(event, RamAlmostFull):
            print("Attention, la mémoire est presque pleine !")
        else:
            print("event :", event.event)


monitor = MyMonitor(monitorName="ordinateur", logFilePath="logs/ordinateur.log", readOnly=False)

if monitor.start():
    monitor.wait(10)        # le programme attend ici pendant 10 secondes
    monitor.stop()
```

Pour un programme qui doit tourner sans fin, écris `monitor.wait()` sans durée.

```mermaid
sequenceDiagram
    participant P as Ton programme
    participant M as MyMonitor
    participant L as logs/ordinateur.log
    P->>M: start()
    M-->>P: True
    loop toutes les 5 secondes, en arrière-plan
        M->>M: lit le processeur, la RAM et les disques
        opt une limite est dépassée
            M->>L: écrit l'event
            M->>M: on_event(event), ton code
        end
    end
    P->>M: stop()
```

Ce dessin est le même pour les serveurs, les clients et tous les moniteurs : `start`, puis tes méthodes `on_...` sont appelées, puis `stop`.

## Ce qu'il faut retenir

| Idée | Dans le code |
| --- | --- |
| Un objet est verrouillé par défaut | `readOnly=False` pour le modifier ou le démarrer |
| Une méthode dit si elle a réussi | regarde ce qu'elle renvoie |
| Tout se sauvegarde | `to_dict`, `to_json`, `to_bytes` |
| Pour personnaliser, on écrit une classe fille | `on_event`, `on_message`, `on_start` |

Suite : [Créer une application](guide/creer-une-application.md) ou [Architecture](architecture.md)
