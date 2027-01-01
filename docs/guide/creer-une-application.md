# Créer une application

[Sommaire](../README.md) · Avant : [Installation](../installation.md)

Ce guide crée une petite application, étape par étape. Il suffit de connaître les bases de Python.

## 1. Créer le dossier

Dans le dossier de senna, crée un dossier `applications`, puis un dossier pour ton application :

```text
senna/
└── applications/
    └── horloge/
        ├── application.json
        └── main.py
```

## 2. Écrire la fiche

Le fichier `application.json` présente ton application :

```json
{
    "name": "horloge",
    "version": "1.0.0",
    "author": "ton nom",
    "description": "écrit l'heure régulièrement",
    "startFile": "main.py",
    "startsWithSenna": false
}
```

| Clé | Rôle | Obligatoire |
| --- | --- | --- |
| `name` | le nom, 100 caractères au maximum | oui |
| `version` | la version, `1.0.0` par défaut | non |
| `author` | ton nom | non |
| `description` | ce que fait l'application, 1 000 caractères au maximum | non |
| `startFile` | le fichier à lancer, `main.py` par défaut | non |
| `startsWithSenna` | `true` si elle souhaite être lancée en même temps que senna | non |

## 3. Écrire le code

Dans `main.py`, écris une classe fille de `Application` :

```python
from classes.applications.application import Application
from classes.tools.timeTools.timeTool import TimeTool


class ClockApplication(Application):
    def on_start(self):
        self.write_log("l'horloge démarre")

        # wait_stop attend 5 secondes, et renvoie True si senna demande l'arrêt
        while self.wait_stop(5) == False:
            now = TimeTool.get_current_datetime()
            self.write_log(TimeTool.datetime_to_text(now))

    def on_stop(self):
        self.write_log("l'horloge s'arrête")
```

Il n'y a rien d'autre à écrire : c'est senna qui crée l'objet et appelle tes méthodes.

```mermaid
flowchart TD
    start["senna lance l'application"] --> on_start["on_start()<br/>ton travail"]
    on_start --> loop{"wait_stop(5)"}
    loop -->|"False : continue"| work["Ton travail régulier"]
    work --> loop
    loop -->|"True : arrêt demandé"| on_stop["on_stop()<br/>sauvegarde, au revoir"]
    on_stop --> finish["Fin"]
    on_start -.->|"erreur dans ton code"| on_stop
```

> Utilise toujours `self.wait_stop(durée)` et jamais `time.sleep(durée)`. Avec `time.sleep`, ton application n'entend pas la demande d'arrêt.

## 4. Lancer l'application

Normalement, c'est le programme principal qui le fait. Pour essayer, crée `lancer.py` à la racine du dossier de senna :

```python
from classes.applications.application import Application
from classes.tools.applicationTools.applicationTool import ApplicationTool
from classes.tools.timeTools.timeTool import TimeTool

directory = "applications/horloge"
errors = ApplicationTool.get_application_errors(directory)

if errors != []:
    print("à corriger :", errors)
else:
    application = Application.__init_from_directory__(directory, readOnly=False)

    # c'est toi l'auteur : tu peux l'autoriser
    application.authorize()

    print("lancée :", application.start())
    TimeTool.wait(12)
    print("état :", application.get_state())
    print("arrêtée :", application.stop())
```

Lance-le avec le Python de senna :

```bash
.venv/bin/python lancer.py        # Linux, macOS, Raspberry Pi
.venv\Scripts\python lancer.py    # Windows
```

## 5. Lire le journal

Tout ce que tu écris avec `write_log` est dans `applications/horloge/data/application.log`. Les erreurs de ton code y sont écrites aussi : **c'est le premier endroit où regarder** quand quelque chose ne marche pas.

## 6. Modifier l'application

Après chaque modification, senna refuse de lancer l'application tant qu'elle n'est pas autorisée à nouveau. C'est normal : l'autorisation est donnée pour un contenu précis. Ici, `lancer.py` l'autorise à chaque fois.

## Garder des fichiers

Ton application peut écrire dans son dossier `data`, et **seulement là**. Un fichier écrit à côté de `main.py` changerait le contenu de l'application, et lui ferait perdre son autorisation. `get_data_path` donne le bon chemin :

```python
from classes.applications.application import Application
from classes.tools.fileTools.jsonFileTool import JsonFileTool


class CounterApplication(Application):
    def on_start(self):
        path = self.get_data_path("compteur.json")
        data = JsonFileTool.read_json_file(path, defaultValue={"count": 0})

        data["count"] = data["count"] + 1
        JsonFileTool.write_json_file(path, data)
        self.write_log(f"lancée {data['count']} fois")

        # le travail est fini : l'application s'arrête toute seule
        self.ask_stop()
```

## Utiliser tout le core

Une application peut utiliser toutes les classes de senna. Celle-ci prévient quand la mémoire est presque pleine :

```python
from classes.applications.application import Application
from classes.monitors.systemMonitor import SystemMonitor


class MemoryMonitor(SystemMonitor):
    def on_event(self, event):
        self.application.write_log(event.event, "WARNING")


class MemoryApplication(Application):
    def on_start(self):
        self.monitor = MemoryMonitor(monitorName="mémoire", readOnly=False)
        self.monitor.application = self
        self.monitor.start()
        self.wait_stop()

    def on_stop(self):
        self.monitor.stop()
```

`self.wait_stop()` sans durée attend simplement la demande d'arrêt.

## Prévenir l'utilisateur

Une ligne montre un message sur l'[accueil](../core/accueil.md), à l'écran et dans le navigateur :

```python
self.send_notification("Mémoire presque pleine", "Ferme une application", "warning")
```

Voir [Notifications](../core/notifications.md).

## Aide-mémoire

| Méthode | Effet |
| --- | --- |
| `on_start()` | à écrire : ton travail |
| `on_stop()` | à écrire : le dernier travail. Appelée même si `on_start` a planté |
| `wait_stop(secondes)` | attend, et dit s'il faut s'arrêter |
| `is_stop_asked()` | dit s'il faut s'arrêter, sans attendre |
| `ask_stop()` | arrête l'application depuis son propre code |
| `write_log(texte, niveau)` | écrit dans le journal. Niveaux : `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL` |
| `get_data_path(nom)` | donne le chemin d'un fichier dans `data` |

## Quand ça ne marche pas

| Problème | Cause probable |
| --- | --- |
| `start()` renvoie `False` | l'application n'est pas autorisée, elle est déjà lancée, ou `readOnly=False` a été oublié |
| `authorize()` renvoie `False` | un fichier a changé depuis la création de l'objet : appelle `reload()`, puis autorise |
| L'application s'arrête tout de suite | regarde `data/application.log` : l'erreur y est écrite |
| L'application perd son autorisation toute seule | elle écrit un fichier en dehors de `data` |
| L'application est longue à s'arrêter | un `time.sleep` ou un long travail empêche de lire la demande d'arrêt |

Pour comprendre ce qui se passe derrière, lis [Les applications](../core/applications.md).
