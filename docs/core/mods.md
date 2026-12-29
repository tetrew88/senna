# Les mods

[Sommaire](../README.md) · [Référence](../reference/classes/mods.md)

Cette page explique comment un **programme** gère les mods. Pour écrire un mod, lis le guide [Créer un mod](../guide/creer-un-mod.md).

## L'idée

Un mod est un dossier écrit par un utilisateur, qui **complète ou modifie un programme de senna de l'intérieur** : ajouter un event, remplacer une classe, donner une nouvelle fonction au programme.

```mermaid
flowchart LR
    subgraph p["Un seul programme"]
        program["Ton programme"]
        manager["ModManager<br/>trouve, autorise, active, désactive"]
        registry["ClassRegistry<br/>les classes, par leur nom"]
        subgraph mods["Les mods activés"]
            m1["meteo"]
            m2["jardin"]
        end
        program --> manager
        manager -->|"on_enable, on_disable"| mods
        mods -->|register_class| registry
        program -->|get_class| registry
        manager -->|on_event| program
    end
```

| Classe | Rôle |
| --- | --- |
| `Mod` | la mère des mods des utilisateurs, et la description d'un mod pour senna |
| `ModTool` | trouver, vérifier, autoriser, charger le code |
| `ModManager` | gérer tous les mods d'un programme : c'est surtout elle que tu utilises |

### Mod ou application ?

| | Mod | [Application](applications.md) |
| --- | --- | --- |
| Où travaille son code | **dans** le programme de senna | dans son propre programme |
| Sert à | compléter ou modifier senna | faire un travail à part |
| Peut remplacer une classe du core | oui | non |
| S'il y a une erreur | le mod est désactivé, senna continue | l'application s'arrête, senna continue |
| S'il y a une boucle sans fin | **senna est bloqué** | senna continue |
| Méthodes à écrire | `on_enable`, `on_disable` | `on_start`, `on_stop` |

Pour un travail long ou risqué, choisis une application.

## Le dossier d'un mod

```text
mods/
└── meteo/
    ├── mod.json    la fiche : nom, version, auteur, mods nécessaires...
    ├── main.py     le code de l'utilisateur
    └── data/       les fichiers écrits par le mod
```

## Gérer les mods d'un programme

```python
from classes.mods.modManager import ModManager


class MyModManager(ModManager):
    def on_event(self, event):
        # un mod activé, planté, non autorisé...
        print(self.get_event_text(event))


manager = MyModManager(modsDirectory="mods", logFilePath="logs/mods.log", readOnly=False)
manager.find_mods()       # lit les fiches, n'exécute aucun code

# les nouveaux mods, et ceux dont un fichier a changé
for name in manager.get_unauthorized_mods():
    mod = manager.get_mod(name)
    print(mod.modName, mod.modVersion, "par", mod.modAuthor, ":", mod.modDescription)

    if input("Autoriser ce mod ? (oui/non) ") == "oui":
        manager.authorize_mod(name)

manager.enable_mods()     # active les mods autorisés, dans le bon ordre
print("activés :", manager.enabledModsNames)

# ... le travail de ton programme ...

manager.disable_mods()    # à la fin du programme
```

Un dossier dont la fiche est mauvaise n'apparaît pas dans `find_mods()`. Pour aider son auteur :

```python
from classes.tools.modTools.modTool import ModTool

for directory in ModTool.find_refused_mods("mods"):
    print(directory, ModTool.get_mod_errors(directory))
```

## La vie d'un mod

```mermaid
stateDiagram-v2
    state "disabled" as disabled
    state "enabled" as enabled
    state "crashed" as crashed
    [*] --> disabled: find_mods()
    disabled --> enabled: enable_mod()
    enabled --> disabled: disable_mod()
    enabled --> crashed: erreur dans le mod
    crashed --> enabled: enable_mod()
```

L'état est dans `manager.get_mod(name).modState`.

### Au démarrage suivant

senna retient, avec l'autorisation, si un mod doit être activé au démarrage :

| Ce qui s'est passé | `enable_mods()` l'active au démarrage suivant ? |
| --- | --- |
| Il était activé et le programme s'est terminé (`disable_mods()`) | oui |
| L'utilisateur l'a désactivé (`disable_mod()`) | non, jusqu'à `enable_mod()` |
| Il a planté | non, jusqu'à `enable_mod()` |
| Il a arrêté tout le programme pendant son activation | non, jusqu'à `enable_mod()` |
| Un de ses fichiers a changé | non, il faut l'autoriser à nouveau |

Un mauvais mod ne peut donc pas empêcher senna de démarrer à chaque fois.

## L'autorisation

Un mod est du code Python exécuté dans senna : il peut faire **tout ce que senna peut faire**. L'autorisation n'est pas une cage, c'est la confiance de l'utilisateur dans un contenu précis.

```mermaid
flowchart TD
    a["enable_mod()"] --> b{"Le mod est-il conforme ?<br/>La version de senna suffit-elle ?"}
    b -->|non| no["Refusé : un event dit pourquoi"]
    b -->|oui| c{"L'empreinte des fichiers est-elle<br/>celle que l'utilisateur a acceptée ?"}
    c -->|non| no
    c -->|oui| d["Le code est chargé<br/>(empreinte revérifiée à chaque fichier)"]
    d --> e["on_enable()"]
    e -->|erreur| f["Mod planté, senna continue"]
    e -->|tout va bien| g["Mod activé"]
```

- L'autorisation est donnée pour l'**empreinte** de tous les fichiers du dossier. Un seul caractère changé, et il faut redemander.
- Seul le dossier `data` peut changer librement. Python refuse d'y importer du code.
- Les liens (symlink, jonction) sont refusés.
- Les autorisations sont dans `.senna/modAuthorizations.json`, dans le dossier personnel de l'utilisateur : un mod copié ne peut pas contenir sa propre autorisation.
- `revoke_mod_authorization(name)` retire l'autorisation et désactive le mod.

> N'appelle `authorize_mod()` qu'après un vrai accord de l'utilisateur, jamais automatiquement.

Si un fichier change entre `find_mods()` et `authorize_mod()`, l'autorisation est refusée : l'utilisateur n'a pas vu ce nouveau contenu. Appelle `find_mods()` à nouveau.

Pour être prévenu des nouveaux mods, des plantages et des fichiers qui changent pendant que senna travaille, utilise le [`ModMonitor`](surveillance.md#modmonitor--les-mods). Comme il relit les fichiers tout seul, donne alors l'empreinte que l'utilisateur a vue : `authorize_mod(name, checksum)`.

## Les mods qui ont besoin d'un autre

La fiche d'un mod peut donner une liste `requiredMods`. Le manager respecte l'ordre tout seul :

```mermaid
flowchart LR
    meteo -->|"activé avant"| jardin
    jardin -->|"activé avant"| arrosage
```

- `enable_mod("arrosage")` active d'abord `meteo`, puis `jardin`, puis `arrosage`.
- `disable_mod("meteo")` désactive d'abord `arrosage`, puis `jardin`, puis `meteo`.
- Si `meteo` plante, ceux qui en ont besoin sont désactivés aussi.
- Chaque mod nécessaire doit être autorisé lui aussi.

Pour savoir pourquoi un mod ne peut pas être activé, avant même d'essayer :

```python
print(manager.get_enable_errors("arrosage"))    # [] si tout va bien
print(manager.get_enable_order("arrosage"))     # ['meteo', 'jardin', 'arrosage']
```

## Utiliser ce qu'un mod ajoute

### Une classe

Les mods ajoutent leurs classes dans un [registre](registre.md). Par défaut, le manager a le sien : `manager.classRegistry`. Pour que ton serveur réseau connaisse aussi les events des mods, donne le même registre à tout le monde, **avant** d'activer les mods :

```python
from classes.registries.classRegistry import ClassRegistry

registry = ClassRegistry(readOnly=False)
manager.set_class_registry(registry)
manager.enable_mods()

server.start(secretKey, registry)
```

Une classe remplacée par un mod n'est utilisée que là où la classe est demandée **au registre** (`registry.get_class("Ram")`). Un `import` direct donne toujours la classe d'origine. Si tu veux que les mods puissent changer une partie de ton programme, demande donc ses classes au registre.

Quand un mod est désactivé, ses classes sont retirées et les classes remplacées reviennent. Les objets déjà créés continuent d'exister jusqu'au prochain démarrage du programme. Si le registre est verrouillé, les classes du mod y restent aussi jusque-là.

### Une méthode

`call_mod` appelle une méthode écrite dans un mod :

```python
text = manager.call_mod("meteo", "get_weather_text")

for name in manager.enabledModsNames:
    pages = manager.call_mod(name, "get_pages")    # None si le mod n'a pas cette méthode
```

Si la méthode plante, senna continue, le mod est désactivé et `call_mod` renvoie `None`. `get_loaded_mod(name)` donne l'objet du mod lui-même, mais ses erreurs ne sont alors **pas** bloquées.

## Ce qui est protégé, et ce qui ne l'est pas

| Situation | Résultat |
| --- | --- |
| Erreur dans `on_enable`, `on_disable`, ou dans une méthode appelée par `call_mod` | bloquée, le mod est désactivé |
| `exit()` dans le code d'un mod | bloqué aussi |
| Erreur dans une classe d'un mod que ton programme utilise directement | **pas bloquée** : utilise `try`, puis `manager.crash_mod(name, error)` |
| Boucle sans fin dans un mod | **senna est bloqué** |
| Code malveillant autorisé par l'utilisateur | **pas bloqué** : n'autorise que ce en quoi tu as confiance |

## Les events

Chaque event est écrit dans le journal du manager, puis donné à `on_event`.

| Event ou erreur | Quand |
| --- | --- |
| `ModAuthorized`, `ModAuthorizationRevoked` | l'autorisation est donnée ou retirée |
| `ModEnabled`, `ModDisabled` | le mod est activé ou désactivé |
| `ModCrashed` | le mod a planté. `modErrorName` donne le nom de l'erreur |
| `ModNotAuthorized` | le mod n'est pas autorisé, ou un fichier a changé |
| `ModNotFound` | aucun mod connu ne porte ce nom |
| `FailedEnableMod`, `FailedDisableMod`, `FailedAuthorizeMod` | l'action n'a pas pu être faite. `subEvent` dit souvent pourquoi |
| `FailedRegisterMod` | un autre mod a déjà ce nom |

Le nom du mod est dans `event.targetModName`. Le texte complet d'une erreur est seulement dans le journal du mod, `data/mod.log`, car il peut contenir des informations privées.

> Ne confonds pas `ModDisabled` (le mod est arrêté) et `ModDeactivated` (l'attribut `isActive` de l'objet `Mod` passe à `False`, comme pour toutes les classes).
