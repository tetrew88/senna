# Référence : Notes et minuteurs

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`Note`](#note) · [`Timer`](#timer) · [`SharedElementManager`](#sharedelementmanager) · [`NoteManager`](#notemanager) · [`TimerManager`](#timermanager)

## Note

Fichier : [`classes/notes/note.py`](../../../classes/notes/note.py) · Hérite de : `MainClass`

```text
class which describes a small text shared by the inhabitants: a memo, something to buy, a line of the calendar...:

    it is only the text: NoteManager keeps it and shares it

    security:
        the text and the author are never in the log, in an event or in an error: they are private

    example:
        note = Note(noteText="Pain", noteCategory=NOTE_CATEGORY_SHOPPING, readOnly=False)
        noteManager.add_note(note)
```

**Paramètres de création ajoutés par cette classe**

- `noteText: str = ''`
- `noteCategory: str = 'memo'`
- `noteState: str = 'toDo'`
- `noteAuthor: str = ''`
- `noteDate: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `noteText` | oui | the text, several lines are accepted, a note without text can not be kept (str) |
| `noteCategory` | oui | list where the note is shown: memo, shopping, calendar, or another name (str) |
| `noteState` | oui | state of the note, one of NOTE\_STATES: toDo, done (str) |
| `noteAuthor` | oui | name of the user who wrote it, "" if it is unknown (str) |
| `noteDate` | oui | day of the note in the calendar, written like 2019-03-08, "" for a note without day (str) |

**Méthodes ajoutées par cette classe**

#### `get_hidden_attributes_names` *(statique)*

```python
get_hidden_attributes_names()
```

```text
get the names of the attributes which are never written in an event
(written again by a daughter or a mod which has another private information)
```

Renvoie : list(str)

#### `is_done`

```python
is_done()
```

```text
know if the note is done: bread bought, letter sent...
```

Renvoie : bool

#### `set_done`

```python
set_done(isDone: bool = True)
```

```text
choose if the note is done
(see set_note_done of NoteManager for save it)
```

Renvoie : bool (False if the class is locked or if the value is not conform)

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## Timer

Fichier : [`classes/timers/timer.py`](../../../classes/timers/timer.py) · Hérite de : `MainClass`

```text
class which describes a countdown: ten minutes for the pasta, one hour for the washing machine...:

    a running timer keeps the date of its end: it stays right if senna is stopped then started again
    it does not call anybody: TimerManager looks at the timers and says when one is finished

    example:
        timer = Timer(timerName="Pâtes", timerDuration=600, readOnly=False)
        timer.start()
        timer.get_remaining_time()       # 600.0, then less and less
```

**Paramètres de création ajoutés par cette classe**

- `timerName: str = ''`
- `timerDuration: int = 60`
- `timerState: str = 'ready'`
- `timerEndDate: str = ''`
- `timerPausedTime: float = 0`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `timerName` | oui | name shown to the user, "" for a timer without name (str) |
| `timerDuration` | oui | complete duration, in seconds (int) |
| `timerState` | oui | state of the timer, one of TIMER\_STATES: ready, running, paused, finished (str) |
| `timerEndDate` | oui | date of the end of a running timer, in UTC, "" if it is not running (str) |
| `timerPausedTime` | oui | time which was left when the timer was paused, in seconds (float) |

**Méthodes ajoutées par cette classe**

#### `start`

```python
start()
```

```text
start the countdown, or continue it after a pause (a finished timer starts again from its complete duration)
(see start_timer of TimerManager for save it)
```

Renvoie : bool (False if the class is locked or if the timer is already running)

#### `pause`

```python
pause()
```

```text
stop the countdown and keep the time left
```

Renvoie : bool (False if the class is locked or if the timer is not running)

#### `reset`

```python
reset()
```

```text
stop the countdown and come back to the complete duration
```

Renvoie : bool (False if the class is locked)

#### `finish`

```python
finish()
```

```text
note that the countdown is finished
```

Renvoie : bool (False if the class is locked, if the timer is not running, or if there is still time left)

#### `get_remaining_time`

```python
get_remaining_time()
```

```text
get the time left
(if the clock of the computer was put back, the time left is never longer than the complete duration)
```

Renvoie : float (in seconds, 0 if the timer is finished)

#### `is_time_over`

```python
is_time_over()
```

```text
know if a running timer has no time left: it is then ready to be finished
```

Renvoie : bool

#### `get_remaining_text`

```python
get_remaining_text()
```

```text
get the time left, ready to be shown (a second already started is counted: "0:01" and not "0:00" before the end)
```

Renvoie : str (example: "9:59", "1:00:00")

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## SharedElementManager

Fichier : [`classes/storages/sharedElementManager.py`](../../../classes/storages/sharedElementManager.py) · Hérite de : `ElementManager`

```text
class mother of the managers which share small elements between the programs of the computer: notes, timers...:

    the storage is the meeting point of the programs of the computer: each one has its own manager, and sees at once the changes of the others
    a daughter only says which class it keeps (get_element_class) and gives its events (get_event_classes)

    an element written by the mod of another program is kept complete: here it is shown as its mother
```

**Méthodes ajoutées par cette classe**

#### `get_element_class`

```python
get_element_class()
```

```text
get the class of the elements kept by the manager (its daughters are accepted with it)
```

Renvoie : class

#### `get_max_elements_count`

```python
get_max_elements_count()
```

```text
get the maximum number of elements kept: a new one is refused after it
```

Renvoie : int (0: no limit)

#### `check_element_before_adding`

```python
check_element_before_adding(element: MainClass)
```

```text
check if an element is complete enough to be kept (example: a note without text is refused)
```

Renvoie : bool

#### `open_encrypted_storage`

```python
open_encrypted_storage(storagePath: str)
```

```text
keep the elements in an encrypted file, shared with the other programs of the user
(if it can not be read, nothing is kept: see is_available)
```

Renvoie : bool

#### `get_elements`

```python
get_elements()
```

```text
get the elements, in the order of their creation (the expired ones are not given)
```

Renvoie : list (\[\] if they can not be read)

#### `get_element`

```python
get_element(elementUuid: str)
```

```text
get an element
```

Renvoie : the element (None if it is unknown)

#### `add_element`

```python
add_element(element: MainClass)
```

```text
keep a new element
```

Renvoie : bool (False if it is not conform, already kept, if there are too many elements, or if it can not be saved)

#### `change_element`

```python
change_element(elementUuid: str, method, *values)
```

```text
change an element and save it, without another change at the same time: no event is sent, see update_element
(method: it receives the element, unlocked, then the values, and returns True if the element must be written)
```

Renvoie : the changed element (None if it is unknown, if the method refused, or if it can not be saved)

#### `execute_element_change`

```python
execute_element_change(elementUuid: str, operation: str, failedOperation: str, method, *values)
```

```text
change an element, save it and send its event
(operation and failedOperation: keys of get_event_classes, method: see change_element)
```

Renvoie : bool

#### `update_element`

```python
update_element(elementUuid: str, updateData: dict)
```

```text
change attributes of an element: the keys are the names of the attributes
(if one value is refused, nothing changes)
```

Renvoie : bool

#### `write_attributes`

```python
write_attributes(element: MainClass, updateData: dict)
```

```text
method used by update_element for change the element
```

Renvoie : bool

#### `remove_element`

```python
remove_element(elementUuid: str)
```

```text
remove an element for everybody
```

Renvoie : bool (False if it is unknown or if the storage can not be written)

#### `erase_elements`

```python
erase_elements(elements: list)
```

```text
erase several elements with only one writing
```

Renvoie : int (number of removed elements, 0 if the storage can not be written)

#### `put_element`

```python
put_element(data: dict, element: MainClass, answer: dict)
```

```text
method used by add_element for change the data of the storage, without another change at the same time
```

Renvoie : bool (False if nothing must be written)

#### `take_elements`

```python
take_elements(data: dict, elementsUuids: list)
```

```text
method used by erase_elements for change the data of the storage, without another change at the same time
```

Renvoie : bool (False if nothing must be written: another program has already removed them)

#### `get_class_from_name`

```python
get_class_from_name(className: str)
```

```text
get a class from its name: the class of the elements, or one of its daughters
(a daughter written by a mod is found as soon as the mod is loaded)
```

Renvoie : class (None if the name is unknown)

#### `get_element_record`

```python
get_element_record(element: MainClass, lastRecord: dict = None)
```

```text
get the dict to save for an element: its data and the names of its classes
(lastRecord: record from which it was built. If its class was unknown, its name and its own informations are kept)
```

Renvoie : dict (None if it is not conform)

#### `build_element`

```python
build_element(record: dict)
```

```text
build again an element from its record, with the first of its classes which is known
```

Renvoie : the element (None if the record is damaged)

#### `is_record_expired`

```python
is_record_expired(record: dict)
```

```text
know if the element of a record is expired (a damaged record is kept: nothing is erased alone)
```

Renvoie : bool

#### `emit_element_event`

```python
emit_element_event(operation: str, element: MainClass = None, subEvent: str = '', **values)
```

```text
create an event about an element and emit it: it is written in the log and given to on_event
    - operation: key of get_event_classes: registered, updated, unregistered, failedRegister, failedUpdate, failedUnregister, notFound... (nothing is sent if the daughter does not give it)
    - element: None if it is unknown
    - values: attributes which only exist in this event
```

Renvoie : bool (False if there is no event or if on\_event failed)

## NoteManager

Fichier : [`classes/notes/noteManager.py`](../../../classes/notes/noteManager.py) · Hérite de : `SharedElementManager`

```text
class which keeps and shares the notes of the inhabitants: memos, shopping list, lines of the calendar:

    security:
        the text and the author of a note are never in the log, in an event or in an error: only its category is written
        they are in the storage: it must be encrypted

    example:
        manager = NoteManager.create_computer_manager(notesDirectory)

        manager.write_note("Pain", NOTE_CATEGORY_SHOPPING, "tetrew")
        manager.get_notes(NOTE_CATEGORY_SHOPPING)                      # [the note]
        manager.set_note_done(note.uuid)                               # bought
        manager.remove_done_notes(NOTE_CATEGORY_SHOPPING)              # 1: the bought things leave the list
```

**Méthodes ajoutées par cette classe**

#### `create_computer_manager` *(statique)*

```python
create_computer_manager(notesDirectory: str)
```

```text
method used by the programs for share the notes kept in a folder of this computer
(if they can not be read, nothing is kept: see is_available)
```

Renvoie : NoteManager

#### `get_notes`

```python
get_notes(category: str = '', noteDate: str = '')
```

```text
get the notes, in the order of their creation
    - category: "" for all the categories
    - noteDate: day written like 2019-03-08, "" for all the days
```

Renvoie : list(Note)

#### `get_notes_to_do`

```python
get_notes_to_do(category: str = '')
```

```text
get the notes which are not done (category: "" for all the categories)
```

Renvoie : list(Note)

#### `get_note`

```python
get_note(noteUuid: str)
```

```text
get a note
```

Renvoie : Note (None if it is unknown)

#### `write_note`

```python
write_note(text: str, category: str = 'memo', author: str = '', noteDate: str = '', timeToLive: int = 0)
```

```text
create a note and keep it
```

Renvoie : bool (False if a value is not conform or if it can not be saved)

#### `add_note`

```python
add_note(note: Note)
```

```text
keep a note: all the home pages of the computer show it
```

Renvoie : bool (False if it is not conform, already kept, if there are too many notes, or if it can not be saved)

#### `change_note_text`

```python
change_note_text(noteUuid: str, text: str)
```

```text
change the text of a note
```

Renvoie : bool

#### `set_note_done`

```python
set_note_done(noteUuid: str, isDone: bool = True)
```

```text
choose if a note is done
```

Renvoie : bool (False if it is unknown or if it can not be saved)

#### `write_state`

```python
write_state(note: Note, isDone: bool)
```

```text
method used by set_note_done for change the note
```

Renvoie : bool

#### `remove_note`

```python
remove_note(noteUuid: str)
```

```text
remove a note for everybody
```

Renvoie : bool (False if it is unknown or if the storage can not be written)

#### `remove_done_notes`

```python
remove_done_notes(category: str = '')
```

```text
remove all the notes which are done (category: "" for all the categories)
```

Renvoie : int (number of removed notes)

**Méthodes de ses mères réécrites par cette classe** : `get_element_class`, `get_max_elements_count`, `check_element_before_adding`, `get_event_classes`, `get_event_text`

## TimerManager

Fichier : [`classes/timers/timerManager.py`](../../../classes/timers/timerManager.py) · Hérite de : `SharedElementManager`

```text
class which keeps, shares and watches the timers of the inhabitants:

    a timer started on a screen is seen on all the others, and it stays right after a restart of senna
    a program calls finish_timers regularly (every second for example): only the first one which sees the end of a timer says it

    example:
        manager = TimerManager.create_computer_manager(timersDirectory)

        manager.launch_timer("Pâtes", 600)
        manager.pause_timer(timer.uuid)
        manager.finish_timers(notificationManager)        # [the finished timers]: a notification is sent for each one
```

**Méthodes ajoutées par cette classe**

#### `create_computer_manager` *(statique)*

```python
create_computer_manager(timersDirectory: str)
```

```text
method used by the programs for share the timers kept in a folder of this computer
(if they can not be read, nothing is kept: see is_available)
```

Renvoie : TimerManager

#### `get_timers`

```python
get_timers()
```

```text
get the timers, in the order of their creation
```

Renvoie : list(Timer)

#### `get_running_timers`

```python
get_running_timers()
```

```text
get the timers whose countdown is in progress, the first finished at the beginning
```

Renvoie : list(Timer)

#### `get_timer`

```python
get_timer(timerUuid: str)
```

```text
get a timer
```

Renvoie : Timer (None if it is unknown)

#### `launch_timer`

```python
launch_timer(name: str, duration: int)
```

```text
create a timer and start it at once (duration: in seconds)
```

Renvoie : Timer (None if a value is not conform or if it can not be saved)

#### `add_timer`

```python
add_timer(timer: Timer)
```

```text
keep a timer without starting it
```

Renvoie : bool (False if it is not conform, already kept, if there are too many timers, or if it can not be saved)

#### `start_timer`

```python
start_timer(timerUuid: str)
```

```text
start a timer, or continue it after a pause
```

Renvoie : bool (False if it is unknown, already running, or if it can not be saved)

#### `pause_timer`

```python
pause_timer(timerUuid: str)
```

```text
pause a timer
```

Renvoie : bool (False if it is unknown, not running, or if it can not be saved)

#### `reset_timer`

```python
reset_timer(timerUuid: str)
```

```text
stop a timer and come back to its complete duration
```

Renvoie : bool (False if it is unknown or if it can not be saved)

#### `remove_timer`

```python
remove_timer(timerUuid: str)
```

```text
remove a timer for everybody
```

Renvoie : bool (False if it is unknown or if the storage can not be written)

#### `finish_timers`

```python
finish_timers(notificationManager: NotificationManager = None)
```

```text
method called regularly by the programs for finish the timers which have no time left
(several programs can call it: only the first one changes the timer, sends the event and the notification)
```

Renvoie : list(Timer) (timers finished by this call)

#### `write_action`

```python
write_action(timer: Timer, action: str)
```

```text
method used by the other methods for change a timer (action: name of a method of Timer: start, pause, reset, finish)
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `get_element_class`, `get_max_elements_count`, `get_event_classes`, `get_event_text`
