# Notes et minuteurs

[Sommaire](../README.md) · [Référence](../reference/classes/notes-et-minuteurs.md) · Avant cette page : [Notifications](notifications.md)

Les habitants partagent de petites **notes** (un pense-bête, la liste des courses, une ligne du calendrier) et des **minuteurs** (dix minutes pour les pâtes).

```mermaid
flowchart LR
    a["Interface de tetrew"] --> notes["NoteManager<br/>.senna/notes"]
    b["Une appli ou un mod"] --> notes
    a --> timers["TimerManager<br/>.senna/timers"]
    timers -->|à la fin| notification["NotificationManager"]
```

Tous les programmes du même utilisateur, sur la même machine, voient les mêmes notes et les mêmes minuteurs.

## Les notes

```python
from globalValues import NOTE_CATEGORY_SHOPPING
from classes.notes.noteManager import NoteManager

manager = NoteManager.create_computer_manager(directory)
manager.write_note("Pain", NOTE_CATEGORY_SHOPPING, "tetrew")
manager.write_note("Dentiste", "calendar", noteDate="2027-01-05")

for note in manager.get_notes_to_do(NOTE_CATEGORY_SHOPPING):
    print(note.noteText)
    manager.set_note_done(note.uuid)

manager.remove_done_notes(NOTE_CATEGORY_SHOPPING)
```

| Attribut | Ce que c'est |
| --- | --- |
| `noteText` | le texte, 300 caractères au plus |
| `noteCategory` | la liste où elle est rangée : `memo`, `shopping`, `calendar`, ou le nom de ton choix |
| `noteState` | `toDo` (à faire) ou `done` (fait) |
| `noteAuthor` | le nom de la personne qui l'a écrite |
| `noteDate` | son jour dans le calendrier, comme `2027-01-05`, ou rien |

## Les minuteurs

```python
from classes.timers.timerManager import TimerManager

manager = TimerManager.create_computer_manager(directory)
timer = manager.launch_timer("Pâtes", 600)
timer.get_remaining_text()                    # "10:00"
manager.pause_timer(timer.uuid)
manager.start_timer(timer.uuid)               # il continue
manager.finish_timers(notificationManager)    # à appeler chaque seconde
```

- Un minuteur garde l'heure de sa fin : il reste juste si senna s'arrête puis redémarre.
- `finish_timers` termine ceux qui sont arrivés à zéro. Plusieurs programmes peuvent l'appeler : un seul envoie la notification.
- Un minuteur dure 24 heures au plus, et il y en a 30 au plus.

## Les droits

| | Invité | Habitant (`SuperUser`) | Administrateur |
| --- | --- | --- | --- |
| écrire les notes et les courses (`writeNotes`) | non | oui | oui |
| utiliser les minuteurs (`useTimers`) | non | oui | oui |

Un administrateur peut les changer pour une personne, voir [Autorisations](autorisations.md). C'est le programme qui affiche les notes qui vérifie ces droits.

## Vie privée

Le texte d'une note et son auteur sont chiffrés dans le fichier. Ils n'apparaissent jamais dans un event, une erreur ou un journal : seule la catégorie y est. Le nom d'un minuteur, lui, est écrit dans le journal.

## Les events

`NoteRegistered`, `NoteUpdated`, `NoteCompleted`, `NoteReopened`, `NoteUnregistered`, `TimerStarted`, `TimerPaused`, `TimerResetted`, `TimerFinished`, et l'erreur qui correspond. Ils passent par le bus des notifications, voir [Les bus](bus.md).

## Partager autre chose

`SharedElementManager` est la mère de ces deux managers. Un mod qui veut partager ses propres éléments n'écrit que deux méthodes : `get_element_class` et `get_event_classes`.

```python
class RecipeManager(SharedElementManager):
    def get_element_class(self):
        return Recipe
```

## Limite

Les notes et les minuteurs restent sur la machine où ils sont écrits : ils ne passent pas encore d'un Raspberry à l'autre.
