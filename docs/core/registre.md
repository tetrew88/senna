# Le registre des classes

[Sommaire](../README.md) · [Référence](../reference/classes/base.md#classregistry)

`ClassRegistry` donne une classe à partir de son **nom**. C'est utile quand un programme reçoit le texte `"RamAlmostFull"` par le réseau ou dans un fichier : il faut retrouver la classe Python pour recréer l'objet.

```mermaid
flowchart LR
    data["Données reçues<br/>className : RamAlmostFull"] --> registry["ClassRegistry"]
    files[("Les fichiers du dossier classes")] -->|"noms lus à la création"| registry
    mods["Classes ajoutées<br/>avec register_class"] --> registry
    registry --> object["Un vrai objet RamAlmostFull"]
```

## Utiliser le registre

```python
from classes.events.event import Event
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramAlmostFull import RamAlmostFull
from classes.registries.classRegistry import ClassRegistry

registry = ClassRegistry()

print(registry.have_class("Ram"))                       # True
print(registry.search_classes_names("ramalmost"))       # ['RamAlmostFull']

data = RamAlmostFull().to_dict()                        # comme si elles venaient du réseau
event = registry.create_instance_from_dict(data, awaitedClass=Event)
print(type(event).__name__)                             # RamAlmostFull
```

`awaitedClass` est une sécurité : ici, tout ce qui n'est pas un event est refusé (`None`). Donne-la toujours pour des données qui viennent d'ailleurs.

## Les classes du core sont trouvées toutes seules

Rien n'est à écrire quand une classe est ajoutée au core. Le registre lit le nom des fichiers : `ram.py` contient `Ram`. Le fichier n'est chargé que la première fois où la classe est demandée, donc créer un registre est rapide.

C'est pour cela qu'il faut **un fichier par classe, du même nom**.

## Ajouter ses propres classes

```python
from classes.events.event import Event
from classes.registries.classRegistry import ClassRegistry


class RainDetected(Event):
    def __init__(self, event: str = "rain detected", className: str = "RainDetected", **attributes):
        super().__init__(event=event, className=className, **attributes)


registry = ClassRegistry(readOnly=False)
print(registry.register_class(RainDetected))        # True
registry.lock()                                     # plus rien ne peut être ajouté

print(registry.get_class("RainDetected"))
```

Ajoute tes classes au démarrage, puis verrouille le registre. Les classes ajoutées ne sont pas sauvegardées : il faut les ajouter à **chaque** démarrage.

## Remplacer une classe du core

Une classe du core peut être remplacée par une de ses **filles**. Le reste de senna continue de marcher, car la fille a toutes les méthodes de sa mère.

```python
from classes.registries.classRegistry import ClassRegistry
from classes.utils.files.file import File


class File(File):
    def get_title(self):
        return self.fileName.upper()


registry = ClassRegistry(readOnly=False)
print(registry.register_class(File))                        # False : le nom est déjà pris
print(registry.register_class(File, replaceClass=True))     # True

registry.unregister_class("File")                           # la classe du core revient
```

Le remplacement concerne les objets créés **par le registre**. Un `import` direct donne toujours la classe d'origine.

Un [mod](mods.md) peut faire les deux, ajouter et remplacer, sans toucher au programme : ses classes sont retirées quand il est désactivé.

## Avec le réseau

Le serveur et le client créent leur propre registre, avec les classes du core. Pour échanger tes propres events, donne-leur le tien, avec les mêmes classes des deux côtés :

```python
server.start(secretKey, registry)
client.start(secretKey, registry)
```
