# Créer un mod

[Sommaire](../README.md) · Avant : [Installation](../installation.md)

Un mod ajoute ou change quelque chose **dans** un programme de senna. Ce guide en crée un, étape par étape. Il suffit de connaître les bases de Python.

> Si tu veux plutôt un petit programme à part, qui travaille tout seul, crée une [application](creer-une-application.md). La différence est expliquée [ici](../core/mods.md#mod-ou-application-).

## 1. Créer le dossier

Dans le dossier de senna, crée un dossier `mods`, puis un dossier pour ton mod :

```text
senna/
└── mods/
    └── meteo/
        ├── mod.json
        ├── main.py
        └── rainDetected.py
```

## 2. Écrire la fiche

Le fichier `mod.json` présente ton mod :

```json
{
    "name": "meteo",
    "version": "1.0.0",
    "author": "ton nom",
    "description": "ajoute la pluie à senna",
    "startFile": "main.py",
    "sennaVersion": "1.0.0",
    "requiredMods": []
}
```

| Clé | Rôle | Obligatoire |
| --- | --- | --- |
| `name` | le nom, 100 caractères au maximum. Deux mods ne peuvent pas avoir le même | oui |
| `version` | la version de ton mod, `1.0.0` par défaut | non |
| `author` | ton nom | non |
| `description` | ce que fait le mod, 1 000 caractères au maximum | non |
| `startFile` | le fichier à charger, `main.py` par défaut. Lettres, chiffres et `_` seulement | non |
| `sennaVersion` | la version de senna la plus ancienne qui convient (`SENNA_VERSION` dans `globalValues/modValues.py`) | non |
| `requiredMods` | les noms des mods qui doivent être activés avant le tien | non |

## 3. Écrire le code

Ce mod ajoute un nouvel event à senna. Dans `rainDetected.py` :

```python
from classes.events.event import Event


class RainDetected(Event):
    def __init__(self, event: str = "rain detected", className: str = "RainDetected", **attributes):
        super().__init__(event=event, className=className, **attributes)
```

Dans `main.py`, écris **une seule** classe fille de `Mod` :

```python
from classes.mods.mod import Mod

from .rainDetected import RainDetected


class WeatherMod(Mod):
    def on_enable(self):
        self.register_class(RainDetected)
        self.write_log("la météo est prête")

    def on_disable(self):
        self.write_log("au revoir")

    def get_weather_text(self):
        return "il pleut"
```

> Pour importer un autre fichier de ton mod, mets toujours un **point** devant son nom : `from .rainDetected import ...`.

Il n'y a rien d'autre à écrire : c'est senna qui crée l'objet et appelle tes méthodes.

```mermaid
flowchart TD
    load["senna charge ton code"] --> on_enable["on_enable()<br/>ajoute tes classes, prépare"]
    on_enable --> active["Mod activé<br/>le programme utilise tes classes<br/>et tes méthodes"]
    active -->|"arrêt demandé"| on_disable["on_disable()<br/>sauvegarde, au revoir"]
    on_disable --> removed["Tes classes sont retirées"]
    on_enable -.->|"erreur dans ton code"| on_disable
```

`on_enable` doit finir vite : senna attend sa fin. Pour un travail long, regarde [plus bas](#travailler-en-arrière-plan).

## 4. Essayer le mod

Normalement, c'est le programme principal qui gère les mods. Pour essayer, crée `essayer.py` à la racine du dossier de senna :

```python
from classes.mods.modManager import ModManager
from classes.tools.modTools.modTool import ModTool


class TestManager(ModManager):
    def on_event(self, event):
        print("event :", self.get_event_text(event))


for directory in ModTool.find_refused_mods("mods"):
    print("à corriger :", directory, ModTool.get_mod_errors(directory))

manager = TestManager(modsDirectory="mods", readOnly=False)
manager.find_mods()

# c'est toi l'auteur : tu peux l'autoriser
manager.authorize_mod("meteo")

if manager.enable_mod("meteo"):
    # la classe ajoutée par ton mod
    RainDetected = manager.classRegistry.get_class("RainDetected")
    print("nouvel event :", RainDetected().event)

    # la méthode de ton mod
    print("réponse du mod :", manager.call_mod("meteo", "get_weather_text"))

manager.disable_mods()
```

Lance-le avec le Python de senna :

```bash
.venv/bin/python essayer.py        # Linux, macOS, Raspberry Pi
.venv\Scripts\python essayer.py    # Windows
```

Tu dois voir :

```text
event : mod authorized: meteo
event : mod enabled: meteo
nouvel event : rain detected
réponse du mod : il pleut
event : mod disabled: meteo
```

> Dans `essayer.py`, tout le contenu du mod est autorisé sans question. Ne fais cela qu'avec **tes** mods.

## 5. Lire le journal

Tout ce que tu écris avec `write_log` est dans `mods/meteo/data/mod.log`. Les erreurs de ton code y sont écrites aussi, avec leur ligne : **c'est le premier endroit où regarder** quand quelque chose ne marche pas.

## 6. Modifier le mod

Après chaque modification, senna refuse d'activer le mod tant qu'il n'est pas autorisé à nouveau. C'est normal : l'autorisation est donnée pour un contenu précis. Ici, `essayer.py` l'autorise à chaque fois.

## Garder des fichiers

Ton mod peut écrire dans son dossier `data`, et **seulement là**. Un fichier écrit à côté de `main.py` changerait le contenu du mod, et lui ferait perdre son autorisation. `get_data_path` donne le bon chemin :

```python
from classes.mods.mod import Mod
from classes.tools.fileTools.jsonFileTool import JsonFileTool


class CounterMod(Mod):
    def on_enable(self):
        # le premier message crée le dossier data
        self.write_log("je compte")

        path = self.get_data_path("compteur.json")
        data = JsonFileTool.read_json_file(path, defaultValue={"count": 0})

        data["count"] = data["count"] + 1
        JsonFileTool.write_json_file(path, data)
        self.write_log(f"activé {data['count']} fois")
```

## Changer une classe de senna

Un mod peut remplacer une classe du core par sa **fille**, qui porte le même nom. Le reste continue de marcher, car la fille a toutes les méthodes de sa mère :

```python
from classes.mods.mod import Mod
from classes.systems.systemComponents.systemStockages.ram import Ram as SennaRam


class Ram(SennaRam):
    def get_advice(self):
        advice = "tout va bien"

        if self.stockageUsagePercentage > 80:
            advice = "ferme quelques programmes"

        return advice


class RamMod(Mod):
    def on_enable(self):
        self.register_class(Ram, replaceClass=True)
```

La nouvelle classe est utilisée partout où le programme demande `Ram` au [registre](../core/registre.md#remplacer-une-classe-du-core), et l'ancienne revient quand le mod est désactivé. Un programme qui fait un `import` direct garde la classe d'origine.

Un mod peut aussi ajouter un droit, par exemple « Écouter la musique » : voir [Ajouter un droit](../core/autorisations.md#ajouter-un-droit).

## Utiliser un autre mod

Le mod `jardin` a besoin de l'event ajouté par `meteo`. Sa fiche le dit :

```json
{
    "name": "jardin",
    "description": "arrose s'il ne pleut pas",
    "requiredMods": ["meteo"]
}
```

senna active alors `meteo` en premier, et `get_class` donne sa classe :

```python
from classes.mods.mod import Mod


class GardenMod(Mod):
    def on_enable(self):
        RainDetected = self.get_class("RainDetected")
        self.write_log(f"event trouvé : {RainDetected().event}")
```

## Travailler en arrière-plan

Un [moniteur](../core/surveillance.md) travaille à côté, sans bloquer senna. Celui-ci prévient quand la mémoire est presque pleine :

```python
from classes.mods.mod import Mod
from classes.monitors.systemMonitor import SystemMonitor


class MemoryMonitor(SystemMonitor):
    def on_event(self, event):
        self.mod.write_log(event.event, "WARNING")


class MemoryMod(Mod):
    # None : on_disable est appelée même si on_enable a planté avant de créer le moniteur
    monitor = None

    def on_enable(self):
        self.monitor = MemoryMonitor(monitorName="mémoire", readOnly=False)
        self.monitor.mod = self
        self.monitor.start()

    def on_disable(self):
        if self.monitor is not None:
            self.monitor.stop()
```

Arrête toujours dans `on_disable` ce que tu as lancé dans `on_enable` : senna ne peut pas le faire à ta place.

## Aide-mémoire

| Méthode | Effet |
| --- | --- |
| `on_enable()` | à écrire : ajoute tes classes, prépare ton travail |
| `on_disable()` | à écrire : arrête et sauvegarde. Appelée même si le mod a planté |
| `register_class(Classe)` | ajoute une classe à senna. `replaceClass=True` pour remplacer celle du même nom |
| `get_class(nom)` | donne une classe de senna ou d'un autre mod |
| `write_log(texte, niveau)` | écrit dans le journal. Niveaux : `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL` |
| `get_data_path(nom)` | donne le chemin d'un fichier dans `data` |

## Quand ça ne marche pas

| Problème | Cause probable |
| --- | --- |
| Le mod n'est pas trouvé | sa fiche est mauvaise : `ModTool.get_mod_errors("mods/meteo")` dit pourquoi |
| `enable_mod()` renvoie `False` | `manager.get_enable_errors("meteo")` dit pourquoi. S'il renvoie `[]`, regarde `data/mod.log` |
| `authorize_mod()` renvoie `False` | un fichier a changé depuis `find_mods()` : appelle-la à nouveau. Ou `readOnly=False` a été oublié |
| `startFile must contain one daughter of Mod` | `main.py` doit contenir une seule classe fille de `Mod` |
| `No module named 'rainDetected'` | il manque le point : `from .rainDetected import ...` |
| `register_class()` renvoie `False` | le nom est déjà pris : ajoute `replaceClass=True`, ou change le nom |
| Le mod n'est plus activé au démarrage | il a planté ou a été désactivé : corrige-le, puis `enable_mod()` |
| Le mod perd son autorisation tout seul | il écrit un fichier en dehors de `data` |
| Un fichier n'est pas écrit dans `data` | le dossier `data` n'existe pas encore : il est créé par le premier `write_log` |
| senna ne répond plus | `on_enable` ne se termine pas : utilise un moniteur, ou une [application](creer-une-application.md) |

Pour comprendre ce qui se passe derrière, lis [Les mods](../core/mods.md).
