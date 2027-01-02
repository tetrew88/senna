# Référence : Mode enfant

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`ChildMode`](#childmode) · [`ChildModeManager`](#childmodemanager)

## ChildMode

Fichier : [`classes/childModes/childMode.py`](../../../classes/childModes/childMode.py) · Hérite de : `MainClass`

```text
class which describes what an adult chose for a child: a simple home page, a daily time in front of the screen, hours:

    each limit can stay off: 0 for a daily time, "" for an hour, False for the simple home page
    it only calculates: ChildModeManager keeps it, and the interface locks the screen

    example:
        childMode = ChildMode(childModeUserName="lea", childModeDailyTime=60, childModeEndHour="20:00", readOnly=False)
        childMode.add_used_time(1800)
        childMode.get_remaining_time()          # 1800: half an hour
        childMode.get_refusal_reason()          # "": the screen is allowed
```

**Paramètres de création ajoutés par cette classe**

- `childModeUserName: str = ''`
- `childModeState: str = 'enabled'`
- `childModeHomeIsSimple: bool = True`
- `childModeItems: list = None`
- `childModeDailyTime: int = 0`
- `childModeWeekendTime: int = 0`
- `childModeStartHour: str = ''`
- `childModeEndHour: str = ''`
- `childModeUsedDay: str = ''`
- `childModeUsedTime: float = 0`
- `childModeAllowedUntil: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `childModeUserName` | oui | name of the account of the child (str) |
| `childModeState` | oui | state of the child mode, one of CHILD\_MODE\_STATES: enabled, disabled (str) |
| `childModeHomeIsSimple` | oui | allow to know if the home page only shows childModeItems (bool) |
| `childModeItems` | oui | things allowed on the simple home page, the interface chooses their names, example: application:Minuteur (list) |
| `childModeDailyTime` | oui | daily time from monday to friday, in minutes, 0: no limit (int) |
| `childModeWeekendTime` | oui | daily time of the weekend, in minutes, 0: no limit (int) |
| `childModeStartHour` | oui | first hour allowed, in the local time, "": no limit (str) |
| `childModeEndHour` | oui | hour of the end, in the local time, "": no limit (str) |
| `childModeUsedDay` | oui | day of childModeUsedTime, in the local time, written like 2019-03-08 (str) |
| `childModeUsedTime` | oui | time already used this day, in seconds (float) |
| `childModeAllowedUntil` | oui | end of the time given by an adult in addition, in UTC, "" if nothing was given (str) |

**Méthodes ajoutées par cette classe**

#### `get_hour_seconds` *(statique)*

```python
get_hour_seconds(hour: str)
```

```text
get the number of seconds between midnight and an hour
```

Renvoie : int

#### `is_enabled`

```python
is_enabled()
```

```text
know if the limits are used
```

Renvoie : bool

#### `is_item_allowed`

```python
is_item_allowed(item: str)
```

```text
know if the child can see something on its home page
```

Renvoie : bool (True if the home page is not limited)

#### `get_today_time`

```python
get_today_time()
```

```text
get the daily time of today
```

Renvoie : int (in minutes, 0: no limit)

#### `get_used_time`

```python
get_used_time()
```

```text
get the time already used today
(if the clock was put back, the time of the last day is kept: changing the date gives nothing)
```

Renvoie : float (in seconds)

#### `add_used_time`

```python
add_used_time(seconds)
```

```text
count a time in front of the screen
(see count_time of ChildModeManager for save it)
```

Renvoie : bool (False if the class is locked or if the time is not conform)

#### `give_time`

```python
give_time(minutes: int)
```

```text
give a time in addition, from now, also after the end of the daily time or of the hours
(see give_time of ChildModeManager for save it)
```

Renvoie : bool (False if the class is locked, if the time is not conform, or if there is no limit)

#### `get_given_time`

```python
get_given_time()
```

```text
get what is left of the time given by an adult
```

Renvoie : float (in seconds, 0 if nothing was given)

#### `get_remaining_daily_time`

```python
get_remaining_daily_time()
```

```text
get what is left of the daily time
```

Renvoie : float (in seconds, CHILD\_MODE\_NO\_LIMIT without daily time)

#### `get_remaining_hours_time`

```python
get_remaining_hours_time()
```

```text
get the time before the end of the allowed hours
(without start: from midnight, without end: until midnight. From 20:00 to 07:00: the night)
```

Renvoie : float (in seconds, 0 outside the hours, CHILD\_MODE\_NO\_LIMIT without hours)

#### `get_remaining_time`

```python
get_remaining_time()
```

```text
get the time left before the end: the shortest of the daily time and of the hours, or the given time if it is longer
```

Renvoie : float (in seconds, 0 if the screen is refused, CHILD\_MODE\_NO\_LIMIT without limit)

#### `get_refusal_reason`

```python
get_refusal_reason()
```

```text
know if the screen is refused now, and why
```

Renvoie : str ("" if it is allowed, else CHILD\_MODE\_REASON\_TIME or CHILD\_MODE\_REASON\_HOURS)

**Méthodes de ses mères réécrites par cette classe** : `get_local_datetime`, `update`, `to_dict`, `from_dict`

## ChildModeManager

Fichier : [`classes/childModes/childModeManager.py`](../../../classes/childModes/childModeManager.py) · Hérite de : `SharedElementManager`

```text
class which keeps the child mode of each account, and counts the time in front of the screen:

    the methods do not check who calls them: the program checks the right of the adult before

    example:
        manager = ChildModeManager.create_computer_manager(childModesDirectory)

        manager.set_child_mode("lea", {"childModeDailyTime": 60, "childModeWeekendTime": 120, "childModeEndHour": "20:00"})
        manager.count_time("lea", 30)                  # called regularly when lea uses the screen
        manager.get_refusal_reason("lea")              # "" if the screen is allowed
        manager.give_time("lea", 15)                   # a quarter of an hour in addition, from now
```

**Méthodes ajoutées par cette classe**

#### `create_computer_manager` *(statique)*

```python
create_computer_manager(childModesDirectory: str)
```

```text
method used by the programs for share the child modes kept in a folder of this computer
(if they can not be read, nothing is kept: see is_available)
```

Renvoie : ChildModeManager

#### `get_child_modes`

```python
get_child_modes()
```

```text
get the child modes of all the accounts
```

Renvoie : list(ChildMode)

#### `get_child_mode`

```python
get_child_mode(userName: str)
```

```text
get the child mode of an account, also if it is disabled
```

Renvoie : ChildMode (None if nothing was chosen for this account)

#### `get_refusal_reason`

```python
get_refusal_reason(userName: str)
```

```text
know if the screen is refused now to an account, and why
```

Renvoie : str ("" if it is allowed, see get\_refusal\_reason of ChildMode)

#### `get_remaining_time`

```python
get_remaining_time(userName: str)
```

```text
get the time left of an account
```

Renvoie : float (in seconds, CHILD\_MODE\_NO\_LIMIT without limit)

#### `set_child_mode`

```python
set_child_mode(userName: str, updateData: dict)
```

```text
choose the limits of an account: the keys are names of attributes of ChildMode, the other ones do not change
(the child mode is created the first time)
```

Renvoie : bool (False if a value is not conform or if it can not be saved)

#### `remove_child_mode`

```python
remove_child_mode(userName: str)
```

```text
remove all the limits of an account, for example when it is deleted
```

Renvoie : bool (False if nothing was chosen for this account)

#### `count_time`

```python
count_time(userName: str, seconds)
```

```text
method called regularly when a child uses the screen: an event is sent when the time is finished
```

Renvoie : bool (False if there is nothing to count or if it can not be saved)

#### `write_used_time`

```python
write_used_time(childMode: ChildMode, seconds)
```

```text
method used by count_time for change the child mode
```

Renvoie : bool

#### `give_time`

```python
give_time(userName: str, minutes: int)
```

```text
method used by an adult for give a time in addition, from now
```

Renvoie : bool (False if the account has no limit, if the time is not conform, or if it can not be saved)

#### `write_given_time`

```python
write_given_time(childMode: ChildMode, minutes: int)
```

```text
method used by give_time for change the child mode
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `get_element_class`, `get_max_elements_count`, `check_element_before_adding`, `get_event_classes`, `get_event_text`
