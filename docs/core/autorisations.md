# Les autorisations

[Sommaire](../README.md) · [Référence](../reference/classes/utilisateurs.md) · Avant cette page : [Comptes des utilisateurs](utilisateurs.md)

Un **droit** est une chose qu'une personne peut faire : commander les lampes, ouvrir les portes, gérer les comptes... Chaque catégorie de compte a des droits de départ. Un administrateur peut ensuite les changer pour une seule personne : un invité allume les lampes mais n'ouvre pas le garage, sauf si tu le décides.

Une seule classe vérifie les droits, `UserRightManager`, pour l'écran, le navigateur et le réseau.

![La page des droits d'une personne](../images/droits.png)

## Les droits de départ

| Droit | Nom dans le code | Invité | Habitant | Administrateur |
| --- | --- | --- | --- | --- |
| Voir les mesures | `seeMeasures` | oui | oui | oui |
| Commander les lampes | `controlLights` | oui | oui | oui |
| Commander les volets | `controlShutters` |  | oui | oui |
| Régler le chauffage | `controlHeating` |  | oui | oui |
| Commander les autres appareils | `controlDevices` |  | oui | oui |
| Ouvrir portes et portails | `openDoors` |  | oui | oui |
| Commander l'alarme | `controlAlarm` |  | oui | oui |
| Lancer un scénario | `launchScenarios` |  | oui | oui |
| Modifier les scénarios | `manageScenarios` |  | oui | oui |
| Modifier les tâches programmées | `manageProgrammedTasks` |  | oui | oui |
| Ajouter et régler les appareils | `manageDevices` |  |  | oui |
| Lancer les applis | `useApplications` |  | oui | oui |
| Choisir les widgets et l'affichage | `customizeHome` |  | oui | oui |
| Voir les notifications | `seeNotifications` |  | oui | oui |
| Effacer toutes les notifications | `eraseNotifications` |  |  | oui |
| Écrire les notes et les courses | `writeNotes` |  | oui | oui |
| Utiliser les minuteurs | `useTimers` |  | oui | oui |
| Changer les réglages | `changeSettings` |  |  | oui |
| Ajouter et autoriser les applis | `manageApplications` | réservé | réservé | oui |
| Ajouter et autoriser les mods | `manageMods` | réservé | réservé | oui |
| Gérer les comptes | `manageUsers` | réservé | réservé | oui |

- **Réservé** : ce droit ne peut pas être donné à une seule personne. Qui ajoute un programme ou gère les comptes pourrait se donner tous les autres droits. Pour cela, change sa catégorie.
- Un administrateur a toujours tous les droits. On ne peut pas lui en enlever un.
- Un droit vaut pour **toute la maison**, pas pour une seule pièce.
- Sans compte, l'écran permet tout. Avec le mot de passe unique de la maison, le navigateur donne les droits d'un habitant.

Ces valeurs sont dans `USER_RIGHTS`, dans `globalValues`. Le code utilise les constantes `USER_RIGHT_...`, par exemple `USER_RIGHT_OPEN_DOORS`.

## Changer les droits d'une personne

Dans **Réglages**, puis **Mon compte**, puis **Comptes**, touche la personne, puis **Droits**. Chaque droit a son interrupteur. « (changé) » montre ceux qui sont différents de la catégorie, et **Droits de sa catégorie** les remet tous.

Dans un programme, sur la machine qui garde les comptes :

```python
from globalValues import *

manager.set_user_right("lea", USER_RIGHT_OPEN_DOORS, USER_RIGHT_ALLOWED)      # donné
manager.set_user_right("lea", USER_RIGHT_CONTROL_LIGHTS, USER_RIGHT_REFUSED)  # enlevé
manager.set_user_right("lea", USER_RIGHT_OPEN_DOORS, USER_RIGHT_DEFAULT)      # comme sa catégorie
manager.reset_user_rights("lea")                                              # tous comme sa catégorie
```

Le changement vaut tout de suite, même si la personne est déjà connectée. Le compte ne garde que les différences : si la personne change de catégorie, ses autres droits suivent.

## Un âge minimum

Un droit peut demander un âge, par exemple 12 ans pour ouvrir le portail. Dans **Réglages**, **Mon compte**, **Personnes**, puis **Âges pour les droits**, choisis l'âge de chaque droit. Au départ, aucun droit ne demande d'âge.

```python
rights = userManager.get_right_manager()
rights.set_right_minimum_age(USER_RIGHT_OPEN_DOORS, 12)    # 0 : tout âge
```

- L'âge vient de la [personne](personnes.md) liée au compte. Si son âge n'est **pas connu**, le droit est **refusé** : lie d'abord les comptes aux personnes, avec leur date de naissance.
- **Exception** : donne le droit à cette personne dans sa page **Droits**. Son âge ne compte plus.
- Un administrateur n'a pas besoin d'âge, et un droit réservé n'en a jamais.
- Un droit ajouté par un programme ou un mod peut avoir son propre âge de départ : `UserRight(..., userRightMinimumAge=16)`.
- Les autres machines suivent le même âge : la réponse est dans la session.

## Qui a le droit ?

```mermaid
flowchart TD
    ask["Cette personne a-t-elle ce droit ?"] --> connected{"Connectée, et<br/>compte activé ?"}
    connected -->|non| no["Refusé"]
    connected -->|oui| admin{"Administrateur ?"}
    admin -->|oui| yes["Accepté"]
    admin -->|non| reserved{"Droit réservé ?"}
    reserved -->|oui| no
    reserved -->|non| refused{"Enlevé à<br/>cette personne ?"}
    refused -->|oui| no
    refused -->|non| allowed{"Donné à<br/>cette personne ?"}
    allowed -->|oui| yes
    allowed -->|non| category{"Droit de<br/>sa catégorie ?"}
    category -->|oui| age{"Assez âgé pour<br/>ce droit ?"}
    age -->|oui| yes
    age -->|non, ou âge pas connu| no
    category -->|non| no
```

Un droit inconnu, une session terminée ou une erreur pendant la vérification donnent toujours un refus.

## Dans ton application

Une application avec une fenêtre a deux méthodes :

| Méthode | Quand l'utiliser |
| --- | --- |
| `is_allowed(droit)` | pour choisir ce qui est montré. Elle ne dit rien si c'est refusé |
| `check_right(droit)` | quand la personne fait l'action. Un refus donne l'event `UserRightRefused` |

```python
if self.is_allowed(USER_RIGHT_OPEN_DOORS):
    window.add_element(garageButton)

def open_garage(self, value):
    # vérifié de nouveau : le droit a pu être enlevé depuis
    if self.check_right(USER_RIGHT_OPEN_DOORS):
        deviceManager.request_value(garage.uuid, "movement", "opening")
```

Cacher un bouton ne suffit pas : vérifie toujours aussi l'action.

L'application doit pouvoir lire les comptes, avec [`create_user_identifier`](utilisateurs.md#demander-qui-est-connecté). Sans cette méthode, tout est permis sur l'écran, et rien n'est permis à un visiteur du navigateur qui a un compte.

Dans l'interface graphique, les pages, les boutons et les raccourcis suivent déjà ces droits : voir [Ce que voit chaque utilisateur](interfaces.md#ce-que-voit-chaque-utilisateur).

## Les appareils et les scénarios

Le droit dépend de l'appareil et de son rôle :

```python
deviceManager.get_control_right(lamp.uuid)     # "controlLights"
deviceManager.get_control_right(garage.uuid)   # "openDoors"
```

Une serrure, une porte de garage et un portail demandent toujours « Ouvrir portes et portails », et une sirène « Commander l'alarme », même si leur rôle est faux.

Les managers ne connaissent pas les utilisateurs. C'est ton programme qui vérifie, avec `execute` : l'action n'est faite que si tous les droits sont là.

```python
rights = userManager.get_right_manager()
session = userManager.check_session(token)

# commander un appareil
rights.execute(session, [deviceManager.get_control_right(lamp.uuid)], deviceManager.request_value, lamp.uuid, "on", True)

# lancer un scénario
rights.execute(session, scenarioManager.get_launch_rights(scenario.uuid), scenarioManager.run_scenario, scenario.uuid)

# écrire une action dans un scénario
rights.execute(session, scenarioManager.get_writing_rights([action]), scenarioManager.add_action, scenario.uuid, action)
```

- Lancer un scénario demande aussi les droits de **ce qu'il fait**, même à travers un autre scénario. Un invité ne peut donc pas ouvrir le garage avec un scénario.
- Un scénario lancé par un déclencheur, une tâche programmée ou une télécommande ne demande rien : personne n'est connecté. Le droit est vérifié quand quelqu'un écrit le scénario ou la tâche.
- Pour la carte qui [modifie un appareil](modifier-un-appareil.md), donne `editor.set_right_method(self.is_allowed)` : les réglages refusés sont grisés.

## Sur les autres machines

`UserClient` a les mêmes méthodes, avec le jeton de la session :

```python
if userClient.check_right(token, USER_RIGHT_CONTROL_LIGHTS):
    ...
```

Il redemande la session à homeAutomationSystem à chaque fois : un droit enlevé l'est aussitôt partout. Si homeAutomationSystem ne répond pas, c'est refusé. Par le réseau, personne ne peut changer un droit.

## Ajouter un droit

Dans un programme :

```python
from classes.users.userRight import UserRight

rights.add_right(UserRight(userRightName="playMusic", userRightText="Écouter la musique", userRightCategories=["Invited", "SuperUser"]))
```

Dans un mod, écris une classe fille et enregistre-la :

```python
from classes.mods.mod import Mod
from classes.users.userRight import UserRight


class MusicRight(UserRight):
    def __init__(self):
        UserRight.__init__(self, userRightName="playMusic", userRightText="Écouter la musique", userRightCategories=["Invited", "SuperUser"])


class MusicMod(Mod):
    def on_enable(self):
        self.register_class(MusicRight)
```

Le droit apparaît dans la page **Droits**, et se vérifie comme les autres. Un mod ne peut jamais remplacer un droit qui existe déjà. Il peut réécrire `is_allowed_for`, par exemple pour un droit donné seulement le jour.

Une action de scénario ajoutée par un mod dit les droits qu'elle demande en réécrivant `get_needed_rights`.

## Les events

| Event | Quand |
| --- | --- |
| `UserRightRefused` | quelqu'un a essayé de faire une chose sans en avoir le droit. Il donne le droit, le nom et la catégorie |
| `UserRightsChanged`, `FailedChangeUserRights` | un administrateur a changé un droit d'une personne, ou n'a pas pu |
| `UserRightMinimumAgeChanged`, `FailedChangeUserRightMinimumAge` | un administrateur a changé l'âge minimum d'un droit, ou n'a pas pu |
| `UserRightRegistered`, `UserRightUnregistered` | un programme a ajouté ou enlevé un droit |
| `UserRightAlreadyExists`, `UserRightNotFound` | le nom est déjà pris, ou inconnu |

Réécris `on_event` du `UserRightManager` pour réagir, par exemple pour envoyer une [notification](notifications.md). Les refus sont aussi écrits dans `.senna/users/rights.log`.

## Limites

- Une appli lancée depuis l'écran ne sait pas qui est connecté à l'accueil : voir les [limites des comptes](utilisateurs.md#limites).
- Les managers ne vérifient rien eux-mêmes : un programme qui appelle `request_value` sans `execute` ni `check_right` ne demande aucun droit.
- Un mod autorisé travaille dans senna : il peut tout faire. Les droits protègent des personnes, pas des mods.
