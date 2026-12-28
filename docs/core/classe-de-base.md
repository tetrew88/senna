# La classe de base : MainClass

[Sommaire](../README.md) · [Référence](../reference/classes/base.md#mainclass)

`MainClass` est la mère de toutes les classes de senna. Elle donne à chacune une identité, un verrou, une durée de vie, et le pouvoir d'être sauvegardée. Un fichier, un event ou un serveur savent donc tous faire ce qui est décrit ici.

```mermaid
%%{init: {"class": {"hideEmptyMembersBox": true}}}%%
classDiagram
    class MainClass {
        +uuid : identifiant unique
        +readOnly : verrou
        +description, tags, extraData
        +timeToLive : durée de vie
        +instanceVersion : numéro de version
        +checksum : empreinte du contenu
        +lock() unlock()
        +update(dict)
        +clone() diff(autre)
        +to_dict() to_json() to_bytes()
        +from_dict() from_json() from_bytes()
    }
```

## Les attributs utiles

| Attribut | Rôle |
| --- | --- |
| `uuid` | identifiant unique, créé tout seul : deux objets n'ont jamais le même |
| `id` | numéro choisi par ton programme |
| `description` | texte libre |
| `tags` | liste de mots, pour classer |
| `extraData` | dictionnaire libre, pour ranger ce qui n'a pas d'attribut |
| `priority` | de 0 (par défaut) à 3 (haute) |
| `sourceName` | d'où vient l'objet, `senna core` par défaut |
| `readOnly` | `True` : l'objet est verrouillé |
| `isActive` | se change avec `activate()` et `disable()` |
| `timeToLive` | durée de validité en secondes, 0 pour toujours |
| `isExpired` | `True` quand cette durée est dépassée |
| `instanceVersion` | augmente de 1 à chaque modification |
| `checksum` | empreinte du contenu : elle change dès qu'un attribut change |
| `isConform` | `True` si tous les attributs ont une valeur correcte |

## Le verrou

```mermaid
stateDiagram-v2
    direction LR
    state "Verrouillé" as locked
    state "Modifiable" as open
    [*] --> locked: création normale
    [*] --> open: création avec readOnly=False
    locked --> open: unlock()
    open --> locked: lock()
```

```python
from classes.mainClass import MainClass

box = MainClass(description="ma boîte", readOnly=False)
box.description = "ma grande boîte"
print(box.instanceVersion)      # 2

box.lock()

try:
    box.description = "impossible"
except PermissionError:
    print("la boîte est verrouillée")

box.unlock()
```

Le verrou évite les **erreurs**, pas les attaques : n'importe quel code Python peut appeler `unlock()`.

## Ranger des informations

```python
from classes.mainClass import MainClass

lamp = MainClass(description="lampe du salon", readOnly=False)

lamp.add_tag("salon")
lamp.add_tag("lumière")
print(lamp.have_tag("salon"))           # True

lamp.extraData = {"couleur": "blanc chaud"}
print(lamp.extraData["couleur"])        # blanc chaud

# plusieurs attributs en une fois, une clé inconnue est ignorée
lamp.update({"description": "lampe de la cuisine", "priority": 2})
print(lamp.description)                 # lampe de la cuisine
```

## Sauvegarder et recharger

```mermaid
flowchart LR
    object["L'objet"]
    data["dict, json ou bytes"]
    copy["Le même objet<br/>même uuid, mêmes dates"]
    object -->|"to_dict, to_json, to_bytes"| data
    data -->|"__init_from_dict__, __init_from_json__, __init_from_bytes__"| copy
```

```python
from classes.mainClass import MainClass
from classes.tools.fileTools.jsonFileTool import JsonFileTool

lamp = MainClass(description="lampe du salon")
JsonFileTool.write_json_file("lampe.json", lamp.to_dict())

data = JsonFileTool.read_json_file("lampe.json")
sameLamp = MainClass.__init_from_dict__(data)

print(sameLamp == lamp)                 # True
print(sameLamp.uuid == lamp.uuid)       # True
```

| Méthode | Effet |
| --- | --- |
| `Classe.__init_from_dict__(data)` | crée un **nouvel** objet à partir des données |
| `objet.from_dict(data)` | remplace le contenu d'un objet qui **existe déjà**. Si une donnée est mauvaise, rien ne change |
| `objet.update(data)` | change seulement les attributs donnés |

Si tu ne connais pas la classe des données reçues, le [registre des classes](registre.md) la retrouve par son nom.

## Comparer et copier

```python
from classes.mainClass import MainClass

first = MainClass(description="lampe du salon")
second = first.clone(readOnly=False)
second.description = "lampe de la cuisine"

print(first.uuid == second.uuid)                # False : la copie est un autre objet
print(first.diff(second)["description"])        # {'old': 'lampe du salon', 'new': 'lampe de la cuisine'}
```

`==` compare **tout** le contenu, `uuid` et dates compris. Un objet rechargé est donc égal à l'original, mais une copie faite avec `clone()` ne l'est pas. Pour savoir ce qui change entre deux objets, utilise `diff`.

## Une durée de vie

```python
import time
from classes.mainClass import MainClass

ticket = MainClass(description="ticket", timeToLive=1, readOnly=False)
print(ticket.isExpired)         # False

time.sleep(1.5)
print(ticket.isExpired)         # True

ticket.reset_timeToLive()
print(ticket.isExpired)         # False
```

Un objet expiré n'est pas supprimé : `isExpired` est une information, ton programme choisit quoi en faire.

## Les méthodes `check_..._conformity`

Chaque attribut a la sienne, par exemple `check_description_conformity()`. Elle dit si la valeur est correcte. `check_conformity()` vérifie tout l'objet, et c'est la valeur de `isConform`. Elles servent surtout à l'intérieur du core.
