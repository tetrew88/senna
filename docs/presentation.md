# senna en quelques minutes

[Sommaire](README.md) · Pour l'essayer : [Installation](installation.md)

## Le projet

Le but : une maison gérée par **tes** machines, sans dépendre d'un service sur internet. Plusieurs programmes, installés sur des Raspberry Pi, se partagent le travail et se parlent par le réseau de la maison.

```mermaid
flowchart TB
    you(["Toi : écran tactile, ordinateur, téléphone"])
    system["<b>homeAutomationSystem</b><br/>le centre : la maison, les pièces,<br/>les comptes, les décisions"]
    engine["<b>homeAutomationEngine</b><br/>commande les appareils"]
    media["<b>homeAutomationMediaSystem</b><br/>fichiers, musique, jeux"]
    devices["Lampes, relais, capteurs,<br/>télécommandes (Z-Wave...)"]

    you <--> system
    system <-->|"messages chiffrés"| engine
    system <-->|"messages chiffrés"| media
    engine <--> devices
```

Tout passe par `homeAutomationSystem` : les autres programmes ne se parlent pas directement. Il garde la description de la maison et l'envoie à ceux qui en ont besoin.

## Le core

Ces programmes ont presque tous les mêmes besoins. **senna, le core, est la boîte à outils qu'ils partagent** : ce qui est écrit et testé une fois sert partout.

```mermaid
flowchart TB
    programs["Les programmes de la maison"]
    subgraph core["senna, le core"]
        direction TB
        subgraph see["Ce que tu vois"]
            direction LR
            home["Accueil et widgets"] ~~~ web["Navigateur"] ~~~ users["Comptes"]
        end
        subgraph house["Ce qui fait vivre la maison"]
            direction LR
            place["Domicile et pièces"] ~~~ device["Appareils"] ~~~ task["Tâches programmées"]
        end
        subgraph extend["Ce que tu ajoutes"]
            direction LR
            apps["Applications"] ~~~ mods["Mods"]
        end
        subgraph base["Ce qui porte tout le reste"]
            direction LR
            network["Réseau chiffré"] ~~~ monitor["Surveillance"] ~~~ files["Fichiers, système, temps"]
        end
        see ~~~ house ~~~ extend ~~~ base
    end
    programs --> core
```

| Le core sait... | Par exemple |
| --- | --- |
| **montrer** | un [accueil](core/accueil.md) comme sur un téléphone, sur un écran ou dans un [navigateur](core/web.md) |
| **reconnaître** | les [comptes](core/utilisateurs.md) : un invité n'a pas les mêmes droits qu'un administrateur |
| **décrire la maison** | le domicile, ses pièces, son jardin, ses [lampes et ses capteurs](reference/classes/domotique.md) |
| **agir au bon moment** | fermer les volets à 22 h avec une [tâche programmée](reference/classes/temps.md) |
| **parler** | envoyer un [message chiffré](core/reseau.md) à un autre Raspberry Pi |
| **surveiller** | prévenir si un disque est plein, [relancer](core/surveillance.md) un programme qui plante |
| **s'agrandir** | accepter tes [applications](core/applications.md) et tes [mods](core/mods.md), avec ton accord |

![L'accueil de senna avec ses widgets](images/accueil.png)

## Les trois idées à retenir

**1. Tout est une classe, et toutes ont la même mère.** Ce que tu apprends sur l'une sert pour les autres : sauvegarder, recharger, verrouiller. Pour changer un comportement, on écrit une classe fille.

**2. Tout ce qui arrive est un event.** Une lampe s'allume, un programme plante, un disque se remplit : un event le raconte. Ton programme n'a qu'à écouter, avec `on_event`.

**3. Un problème n'arrête pas la maison.** Une appli ou un mod qui plante est arrêté et signalé, et le reste continue.

```mermaid
flowchart LR
    fact["Quelque chose arrive"] --> watch["Un manager ou un moniteur<br/>du core le voit"]
    watch --> event(["Event"])
    event --> choice["on_event :<br/>ton programme décide"]
    choice --> a["Prévenir"]
    choice --> b["Agir"]
    choice --> c["Envoyer à une<br/>autre machine"]
```

## Un exemple : allumer la lumière

C'est le premier usage prévu. Le vocabulaire (la lampe, la demande, la confirmation) est déjà dans le core. Le programme qui parle à la vraie lampe, `homeAutomationEngine`, reste à écrire.

```mermaid
sequenceDiagram
    participant U as Toi
    participant S as homeAutomationSystem
    participant E as homeAutomationEngine
    participant L as Lampe
    U->>S: allume la cuisine
    S->>E: demande, chiffrée
    E->>L: ordre, par radio
    L-->>E: c'est fait
    E-->>S: event « allumée »
    S-->>U: la lampe s'affiche allumée
```

La lampe n'est notée allumée que lorsqu'**elle l'a confirmé**. L'écran montre donc ce qui est vrai, pas ce qui a été demandé.

Tu peux déjà essayer cette partie du core, avec une lampe imaginaire :

```python
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.lightBulb import LightBulb
from classes.homeAutomation.homeAutomationManagers.homeAutomationDeviceManager import HomeAutomationDeviceManager
from classes.storages.elementStorage import ElementStorage


class MyDeviceManager(HomeAutomationDeviceManager):
    def on_event(self, event):
        print("event :", event.event)


lamp = LightBulb(homeAutomationDeviceName="cuisine", readOnly=False)

manager = MyDeviceManager(managerName="appareils", readOnly=False)
manager.open(ElementStorage(storageName="appareils", readOnly=False))
manager.add_device(lamp)

# ici, c'est nous qui répondons à la place de la lampe
manager.set_device_reachable(lamp.uuid)
manager.request_value(lamp.uuid, "on", True)     # la demande
manager.confirm_value(lamp.uuid, "on", True)     # la réponse de la lampe
```

Le dernier event affiché est `home automation device turned on`.

## Le core en chiffres

Fin décembre 2026, le core contient **176 classes** et **6 590 events et erreurs**. Voici de quoi parlent ces 176 classes :

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#4a90d9"}}}}%%
xychart-beta horizontal
    title "Les classes du core, par sujet"
    x-axis ["Interface graphique", "Domotique", "Fichiers et dossiers", "Système et programmes", "Comptes et sécurité", "Applications, mods, web", "Surveillance", "Réseau", "Base, temps et tâches"]
    y-axis "Classes" 0 --> 40
    bar [37, 33, 22, 22, 18, 15, 11, 9, 9]
```

Et leur nombre, à la fin de chaque journée :

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#4a90d9"}}}}%%
xychart-beta
    title "Nombre de classes du core (sans les events)"
    x-axis ["26 déc.", "27 déc.", "28 déc.", "29 déc.", "30 déc."]
    y-axis "Classes" 0 --> 200
    bar [37, 57, 71, 135, 176]
```

Plus de 200 000 petits tests vérifient le tout. GitHub les relance à chaque changement du code, sur Linux, sur Windows et sur le même type de processeur que le Raspberry Pi.

## Où en est le projet

```mermaid
flowchart LR
    subgraph done["Disponible"]
        core["Le core"]
    end
    subgraph next["Prévu"]
        engine["homeAutomationEngine<br/>et le Z-Wave"]
        system["homeAutomationSystem"]
        media["homeAutomationMediaSystem"]
    end
    core --> engine
    core --> system
    core --> media
    classDef ready fill:#c8e6c9,stroke:#2e7d32,color:#1b1b1b
    classDef planned fill:#eceff1,stroke:#607d8b,color:#1b1b1b,stroke-dasharray:5 5
    class core ready
    class engine,system,media planned
```

## Et maintenant ?

| Tu veux... | Va voir |
| --- | --- |
| l'installer et l'essayer | [Installation](installation.md), puis [Premiers pas](premiers-pas.md) |
| créer ta première appli | [Créer une application](guide/creer-une-application.md) |
| comprendre comment c'est construit | [Architecture](architecture.md) |
| tout lire | [Sommaire de la documentation](README.md) |
