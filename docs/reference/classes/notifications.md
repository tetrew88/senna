# Référence : Notifications

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`Notification`](#notification) · [`NotificationManager`](#notificationmanager) · [`NotificationTool`](#notificationtool)

## Notification

Fichier : [`classes/notifications/notification.py`](../../../classes/notifications/notification.py) · Hérite de : `MainClass`

```text
class which describes a message for the user: movement detected, low battery, music added...

    it is only the message: NotificationManager sends it, keeps it, and knows who has read it
    its date is instantiationDatetime, and its timeToLive can erase it alone (example: 3600, useless after one hour)

    security:
        the text is never in the log, in an event or in an error: it can be private
        the title and the name of the sender are in them

    example:
        notification = Notification(notificationTitle="Pile faible", notificationText="Capteur du couloir", notificationLevel=NOTIFICATION_LEVEL_WARNING, readOnly=False)
        notificationManager.send_notification(notification)
```

**Paramètres de création ajoutés par cette classe**

- `notificationTitle: str = ''`
- `notificationText: str = ''`
- `notificationLevel: str = 'information'`
- `notificationSender: str = ''`
- `notificationCount: int = 1`
- `notificationReaders: list = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `notificationTitle` | oui | short text of the message, a notification without title can not be sent (str) |
| `notificationText` | oui | details of the message, several lines are accepted (str) |
| `notificationLevel` | oui | importance of the message (str: information, good, warning, error) |
| `notificationSender` | oui | name of the program or of the scenario which sends it, "" if it is unknown (str) |
| `notificationCount` | oui | number of times that the same message was sent before its reading (int) |
| `notificationReaders` | oui | names of the users who have read it (list(str)) |

**Méthodes ajoutées par cette classe**

#### `get_hidden_attributes_names` *(statique)*

```python
get_hidden_attributes_names()
```

```text
get the names of the attributes which are never written in an event: the text can be private
(written again by a daughter or a mod which has another private information)
```

Renvoie : list(str)

#### `is_read`

```python
is_read(readerName: str = '')
```

```text
know if a user has read the notification
(readerName: "" for know if at least one user has read it)
```

Renvoie : bool

#### `add_reader`

```python
add_reader(readerName: str)
```

```text
note that a user has read the notification
(see read_notification of NotificationManager for save it)
```

Renvoie : bool (False if the class is locked or if the name is not conform)

#### `is_same`

```python
is_same(notification)
```

```text
know if another notification says the same thing: same title, same text, same level and same sender
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## NotificationManager

Fichier : [`classes/notifications/notificationManager.py`](../../../classes/notifications/notificationManager.py) · Hérite de : `ElementManager`

```text
class which sends, keeps and gives the notifications shown to the users

    the storage is the meeting point of the programs of the computer: an application or a scenario sends a notification,
    the home page reads it in the same storage, on the screen and in the browsers. Each one has its own manager

    the same message sent again before its reading does not take another place: its count increases and its date changes
    only the MAX_NOTIFICATIONS newest ones are kept, and those whose timeToLive is exceeded disappear

    each user has its own unread notifications, but a removed notification disappears for everybody

    example:
        manager = NotificationManager.create_computer_manager(notificationsDirectory)

        manager.notify("Pile faible", "Capteur du couloir", NOTIFICATION_LEVEL_WARNING, "domotique")
        manager.get_unread_notifications("tetrew")       -> [the notification]
        manager.read_notifications("tetrew")             -> 1: everything is read

        scenarioManager.add_program_manager(NOTIFICATION_MANAGER, manager)       # the scenarios can send notifications

    security:
        the text of a notification is never in the log, in an event or in an error
        it is in the storage: it must be encrypted
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `notificationsCount` | non | number of notifications kept (int) |

**Méthodes ajoutées par cette classe**

#### `create_computer_manager` *(statique)*

```python
create_computer_manager(notificationsDirectory: str)
```

```text
method used by the programs (home page, applications, scenarios...) for share the notifications kept in a folder of this computer
(if they can not be read, nothing is sent: see is_available)
```

Renvoie : NotificationManager

#### `get_notifications`

```python
get_notifications()
```

```text
get the notifications, the newest first, with the ones sent by the other programs
(the storage is only read again if it changed: it can be called every second)
```

Renvoie : list(Notification) (\[\] if they can not be read, see is\_available)

#### `get_notification`

```python
get_notification(notificationUuid: str)
```

```text
get a notification
```

Renvoie : Notification (None if it is unknown)

#### `get_unread_notifications`

```python
get_unread_notifications(readerName: str)
```

```text
get the notifications that a user has not read, the newest first
```

Renvoie : list(Notification)

#### `notify`

```python
notify(title: str, text: str = '', level: str = 'information', senderName: str = '', timeToLive: int = 0)
```

```text
create a notification and send it

    example:
        manager.notify("Mouvement détecté", "Dans le couloir", NOTIFICATION_LEVEL_WARNING, "domotique")
```

Renvoie : bool (False if a value is not conform or if it can not be saved)

#### `send_notification`

```python
send_notification(notification: Notification)
```

```text
send a notification: all the home pages of the computer show it
```

Renvoie : bool (False if it is locked or not conform, if it was already sent, or if it can not be saved)

#### `read_notification`

```python
read_notification(notificationUuid: str, readerName: str)
```

```text
note that a user has read a notification
```

Renvoie : bool (False if it is unknown, if the name is not conform, or if it can not be saved)

#### `read_notifications`

```python
read_notifications(readerName: str)
```

```text
note that a user has read all the notifications
```

Renvoie : int (number of notifications which were unread, 0 if they can not be saved)

#### `save_reader`

```python
save_reader(notifications: list, readerName: str)
```

```text
method used by the reading methods for save the name of a reader, with only one writing
```

Renvoie : bool

#### `remove_notification`

```python
remove_notification(notificationUuid: str)
```

```text
remove a notification for everybody
```

Renvoie : bool (False if it is unknown or if the storage can not be written)

#### `remove_notifications`

```python
remove_notifications()
```

```text
remove all the notifications for everybody
(one which is sent during the removal stays: nobody has seen it)
```

Renvoie : int (number of removed notifications, 0 if the storage can not be written)

#### `erase_notifications`

```python
erase_notifications(notifications: list)
```

```text
method used by the removing methods for erase notifications with only one writing
```

Renvoie : bool

#### `put_notification`

```python
put_notification(data: dict, notification: Notification, answer: dict)
```

```text
method used by send_notification for change the data of the storage, without another change at the same time
(the same unread message leaves its place to the new one, which takes its count)
```

Renvoie : bool (False if nothing must be written)

#### `note_reader`

```python
note_reader(data: dict, notificationsUuids: list, readerName: str)
```

```text
method used by save_reader for change the data of the storage, without another change at the same time
```

Renvoie : bool (False if nothing must be written: another program has removed them)

#### `take_notifications`

```python
take_notifications(data: dict, notificationsUuids: list)
```

```text
method used by erase_notifications for change the data of the storage, without another change at the same time
```

Renvoie : bool (False if nothing must be written: another program has already removed them)

#### `emit_notification_event`

```python
emit_notification_event(operation: str, notification: Notification = None, subEvent: str = '', **values)
```

```text
create an event about a notification and emit it: it is written in the log and given to on_event
    - notification: None if it is unknown
    - values: attributes which only exist in this event, for example notificationReader
```

Renvoie : bool (False if on\_event failed)

**Méthodes de ses mères réécrites par cette classe** : `get_event_classes`, `get_event_text`

## NotificationTool

Fichier : [`classes/tools/notificationTools/notificationTool.py`](../../../classes/tools/notificationTools/notificationTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functinality of a notification tool

    (it creates, saves and loads the notifications: it keeps nothing and sends nothing, see NotificationManager)

    example:
        notification = NotificationTool.create_notification("Pile faible", "Capteur du couloir", NOTIFICATION_LEVEL_WARNING)
        record = NotificationTool.get_notification_record(notification)      # dict to save, or to send
        notification = NotificationTool.build_notification(record)           # the same notification
```

**Méthodes ajoutées par cette classe**

#### `create_notification` *(statique)*

```python
create_notification(title: str, text: str = '', level: str = 'information', senderName: str = '', timeToLive: int = 0)
```

```text
create a notification
(timeToLive: duration in seconds after which it is useless, 0 for keep it)
```

Renvoie : Notification (None if a value is not conform)

#### `get_class` *(statique)*

```python
get_class(className: str)
```

```text
get a class from its name: Notification, or one of its daughters
(a daughter written by a mod is found as soon as the mod is loaded)
```

Renvoie : class (None if the name is unknown)

#### `get_notification_record` *(statique)*

```python
get_notification_record(notification: Notification, lastRecord: dict = None)
```

```text
get the dict to save for a notification: its data and the names of its classes
    - lastRecord: record from which it was built. If its class was unknown (mod of another program), its name and its own informations are kept
    - the text can be private: the record must be saved in an encrypted file
```

Renvoie : dict ({} if it is not conform)

#### `build_notification` *(statique)*

```python
build_notification(record: dict)
```

```text
build again a notification from its record, with the first of its classes which is known
(the class of a mod of another program is replaced by its mother: its title and its text are shown)
```

Renvoie : Notification (None if the record is damaged)

#### `sort_notifications` *(statique)*

```python
sort_notifications(notifications: list)
```

```text
sort notifications, the newest first, for show them (the other values are ignored)
```

Renvoie : list(Notification)
