# Notifications

[Sommaire](../README.md) · [Référence](../reference/classes/notifications.md) · Avant cette page : [Applications](applications.md) et [Accueil et widgets](accueil.md)

Une **notification** est un court message pour les habitants de la maison : « Mouvement détecté », « Pile faible », « Téléchargement terminé ». Elle s'affiche sur l'accueil, à l'écran et dans le navigateur.

![Trois notifications sur l'accueil](../images/notifications.png)

```mermaid
flowchart LR
    app["Une application"] --> manager["NotificationManager<br/>.senna/notifications"]
    scenario["Un scénario"] --> manager
    program["Un autre programme"] --> manager
    manager --> screen["Accueil à l'écran"]
    manager --> browser["Accueil dans un navigateur"]
```

Tous les programmes du même utilisateur, sur la même machine, partagent les mêmes notifications.

## Depuis une application

Une ligne suffit :

```python
self.send_notification("Téléchargement terminé", "Le film est prêt", "good")
```

| Valeur | Ce que c'est |
| --- | --- |
| `title` | le titre, sur une ligne, 100 caractères au plus (obligatoire) |
| `text` | le texte, 500 caractères au plus |
| `level` | `"information"`, `"good"`, `"warning"` ou `"error"` : il choisit l'icône et la couleur |
| `timeToLive` | après combien de secondes le message ne sert plus à rien. `0` : on le garde |

Le nom de l'application est ajouté tout seul. La méthode renvoie `False` si une valeur est refusée ou si rien n'a pu être écrit.

## Depuis un scénario

L'action « notification » se crée avec `ScenarioTool`. Ici, un mouvement dans le couloir prévient les habitants :

```python
from classes.tools.homeAutomationTools.deviceScenarioTool import DeviceScenarioTool

scenario.add_trigger(DeviceScenarioTool.create_motion_trigger("place", corridor.uuid))
scenario.add_action(DeviceScenarioTool.create_notification_action("Mouvement détecté", "Dans le couloir", "warning"))
```

Et une pile faible, sur n'importe quel appareil du domicile :

```python
scenario.add_trigger(DeviceScenarioTool.create_device_trigger("battery", 20, "domicile", comparison="lower"))
scenario.add_action(DeviceScenarioTool.create_notification_action("Pile faible", "Un appareil a moins de 20 % de pile"))
```

Le programme qui lance les scénarios leur donne le manager une seule fois :

```python
from globalValues import NOTIFICATION_MANAGER

scenarioManager.add_program_manager(NOTIFICATION_MANAGER, self.get_notification_manager())
```

Sans lui, l'action échoue et le scénario le dit. Le nom du scénario est écrit comme expéditeur.

## Sur l'accueil

- Les trois dernières notifications non lues sont sur la première page.
- Le nombre de non lues est écrit sous l'icône ✉ de la barre, visible depuis toutes les pages.
- La page ✉ montre les 20 plus récentes, lues ou non.
- Toucher une notification montre son texte complet, et la marque comme lue.

| | Invité | Habitant (`SuperUser`) | Administrateur |
| --- | --- | --- | --- |
| voir et lire | non | oui | oui |
| effacer une notification | non | oui | oui |
| tout effacer | non | non | oui |

Un administrateur peut changer ces [droits](autorisations.md) pour une personne.

Chaque [compte](utilisateurs.md) a ses propres « non lues ». Une notification effacée disparaît pour tout le monde.

## Ce qui évite d'être noyé

- **Le même message, encore non lu, n'est pas répété** : il remonte en premier, avec le nombre de fois (« Mouvement détecté (3 fois) »).
- **100 notifications au plus** sont gardées : les plus anciennes sont enlevées.

## Utiliser le manager

```python
from classes.notifications.notificationManager import NotificationManager

manager = NotificationManager.create_computer_manager(directory)
manager.notify("Lave-linge terminé", "Tu peux le vider", "good", "buanderie")

for notification in manager.get_unread_notifications("tetrew"):
    print(notification.notificationTitle)
    manager.read_notification(notification.uuid, "tetrew")
```

| Méthode | Ce qu'elle fait |
| --- | --- |
| `notify` | crée et envoie une notification |
| `send_notification` | envoie une notification déjà créée, par exemple celle d'un mod |
| `get_notifications` | toutes, la plus récente en premier |
| `get_unread_notifications` | celles qu'une personne n'a pas lues |
| `read_notification`, `read_notifications` | marque comme lue, une seule ou toutes |
| `remove_notification`, `remove_notifications` | efface pour tout le monde |

Chaque action donne un [event](events-et-erreurs.md) : `NotificationSent`, `NotificationRepeated`, `NotificationRead`, `NotificationUnregistered`, ou l'erreur qui correspond.

## Vie privée

Le **texte** peut être privé : il est chiffré dans le fichier, et n'apparaît jamais dans un event, une erreur ou un journal. Le **titre**, lui, est écrit dans le journal : n'y mets rien de secret.

## Le personnaliser

Un mod peut hériter de `Notification` pour ajouter des informations, par exemple une image. Un programme qui n'a pas ce mod montre quand même le titre et le texte, et ne perd rien en enregistrant.

## Limites

- Les notifications restent sur la machine où elles sont envoyées : elles ne passent pas encore d'un Raspberry à l'autre.
- Le navigateur les montre quand la page est ouverte. Un téléphone verrouillé ne sonne pas.
