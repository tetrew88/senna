# Référence : Classes de base

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`MainClass`](#mainclass) · [`ClassRegistry`](#classregistry) · [`Tool`](#tool)

## MainClass

Fichier : [`classes/mainClass.py`](../../../classes/mainClass.py)

```text
class contained all basic information/functionality of all class of the core:
```

**Paramètres de création ajoutés par cette classe**

- `id: int = 0`
- `readOnly: bool = True`
- `classType: str = 'mainClass'`
- `description: str = 'instance of main class'`
- `extraData: dict = None`
- `classId: int = 0`
- `classLevel: int = 0`
- `classCode: int = 0`
- `className: str = 'mainClass'`
- `isActive: bool = True`
- `instanceVersion: int = 1`
- `classDescription: str = 'class contained all basic information/functinality of all class of the core'`
- `tags: list = None`
- `sourceName: str = 'senna core'`
- `timeToLive: int = 0`
- `priority: int = 0`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `id` | oui | id of the element (int) |
| `readOnly` | oui | allow to know if the class is locked, a locked class can not be modified (bool) |
| `instantiationDatetime` | non | datetime of the creation of the class, in UTC (datetime) |
| `classId` | oui | id of the class (int) |
| `classType` | oui | type of class (str) |
| `classCode` | oui | code of the class (int(hexa)) |
| `classLevel` | oui | level of the class (int (0: default, 1: low, 2: medium, 3: high)) |
| `className` | oui | name of the class (str) |
| `classDescription` | oui | description of the class (str) |
| `instanceVersion` | oui | version of the instance, increased by 1 at each modification (int) |
| `lastModificationDatetime` | oui | datetime of the last modification of the class, in UTC (datetime) |
| `description` | oui | description of the element (str) |
| `extraData` | oui | used for store extra data of the element, the keys must be str (dict) |
| `tags` | oui | list of tag (list(str)) |
| `sourceName` | oui | identification of the source of the class (str) |
| `timeToLive` | oui | duration of validity of the element in seconds, counted since the last modification (int (0: immortal)) |
| `priority` | oui | priority of the element (int (0: default, 1: low, 2: medium, 3: high)) |
| `checksum` | non | fingerprint of the content of the class, it changes if an attribute changes but it is the same on all the computers (str) |
| `isActive` | oui | allow to know if the element is active (bool) |
| `isConform` | non | allow to know if the class is conform, all its attributes have an awaited value (bool) |
| `isExpired` | non | allow to know if the class is expired, its timeToLive is exceeded (bool) |
| `uuid` | non | unique identifier of the element, created automatically (str) |
| `strInstantiationDatetime` | non | text in the local time of the computer (str) |
| `strLastModificationDatetime` | non | text in the local time of the computer (str) |
| `instantiationDatetimeIsoFormat` | non | iso text in UTC, used for save and transmit the datetime (str) |
| `lastModificationDatetimeIsoFormat` | non | iso text in UTC, used for save and transmit the datetime (str) |

**Méthodes ajoutées par cette classe**

#### `get_utc_datetime` *(statique)*

```python
get_utc_datetime(value: datetime)
```

```text
get a datetime in UTC, with its timezone, like all the datetime kept by the core
(a datetime without timezone is in the local time of the computer)
```

Renvoie : datetime (None if the value is not usable)

#### `get_utc_datetime_from_iso_format` *(statique)*

```python
get_utc_datetime_from_iso_format(isoFormat: str)
```

```text
get a datetime in UTC from an iso text
(a text without timezone, like in the data saved by the old versions of the core, is in the local time of the computer)
```

Renvoie : datetime (an exception is raised if the text is not usable: the methods which read data refuse them)

#### `get_local_datetime` *(statique)*

```python
get_local_datetime(value: datetime)
```

```text
get a datetime in the local time of the computer, without timezone: used for show a datetime to a user
```

Renvoie : datetime (None if the value is not usable)

#### `get_displayed_datetime` *(statique)*

```python
get_displayed_datetime(value: datetime)
```

```text
get the datetime to show to a user:
    - a UTC datetime, like all the datetime of the core, is converted in the local time of the computer, without timezone
    - a datetime of another timezone ("Asia/Tokyo") keeps its hour and its timezone
```

Renvoie : datetime

#### `get_str_datetime` *(statique)*

```python
get_str_datetime(value: datetime)
```

```text
get the text of a datetime, in the language of the core and in the local time of the computer: "26 décembre 2026, 14:30:00"
(no timezone is written after a local hour, because babel would write that it is a UTC hour)
```

Renvoie : str

#### `remove_local_datetimes` *(statique)*

```python
remove_local_datetimes(data)
```

```text
remove from the data of a class the texts of its datetimes in local time, also in the classes that it contains
(used for the checksum: it must be the same on all the computers, whatever their timezone, the iso texts in UTC stay in the data)
```

Renvoie : copy of the data

#### `get_attributes_names`

```python
get_attributes_names()
```

```text
get the names of the attributes awaited by the __init__ of the class
(cls: the class which calls the method, example: File.get_attributes_names() -> cls is File)

examples:
    __init__(self, event, eventCode) -> ["event", "eventCode"]
    __init__(self, zoneName, **attributes) -> ["zoneName", and all the names awaited by the __init__ of its mother]
```

Renvoie : list(str)

#### `get_restored_attributes_names` *(statique)*

```python
get_restored_attributes_names()
```

```text
get the names of the attributes which are not given to the __init__ by __init_from_dict__
(example: File reads the disk when it receives a filePath, a saved file must be loaded without reading the disk)

the basic classes give all their attributes to the __init__: the list is empty
```

Renvoie : list(str)

#### `__init_from_dict__`

```python
__init_from_dict__(data: dict)
```

```text
init the class from a dict (example: a dict given by to_dict)

written only one time, here, for all the classes of the core:
    cls is the class which calls the method
    example: File.__init_from_dict__(data) -> cls is File, the method gives a File

a new class has nothing to write for use it, except if:
    an attribute must not be given to its __init__ -> get_restored_attributes_names
    it has informations to restore after its creation -> restore_informations
```

Renvoie : instance of the class which calls the method (KeyError if an attribute is missing in the dict)

#### `__init_from_json__`

```python
__init_from_json__(data)
```

```text
init the class from a json value (example: a text given by to_json), shared by all the classes
```

Renvoie : instance of the class which calls the method

#### `__init_from_bytes__`

```python
__init_from_bytes__(data)
```

```text
init the class from a bytes value (example: bytes given by to_bytes), shared by all the classes
```

Renvoie : instance of the class which calls the method

#### `check_conformity`

```python
check_conformity()
```

```text
check the conformity of the class
```

Renvoie : bool

#### `have_tag`

```python
have_tag(tag: str)
```

```text
check if the class have a specific tag
```

Renvoie : bool

#### `add_tag`

```python
add_tag(tag: str)
```

```text
add a tag to the class tags
```

Renvoie : bool

#### `remove_tag`

```python
remove_tag(tag: str)
```

```text
remove a tag from the class tags
```

Renvoie : bool

#### `reset_timeToLive`

```python
reset_timeToLive()
```

```text
start again the duration of validity of the class
(the timeToLive is counted since the last modification: only this datetime changes)
```

Renvoie : bool

#### `lock`

```python
lock()
```

```text
lock the class, it can not be modified until unlock
```

Renvoie : bool

#### `unlock`

```python
unlock()
```

```text
unlock the class, it can be modified again
```

Renvoie : bool

#### `update`

```python
update(updateData: dict)
```

```text
update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored
(a bad value raise an error, the keys read before it are already updated)
```

Renvoie : bool

#### `update_lastModificationDatetime`

```python
update_lastModificationDatetime()
```

```text
update the lastModificationDatetime of the class: now, in UTC
```

#### `update_instanceVersion`

```python
update_instanceVersion()
```

```text
increase the instanceVersion of the class by 1
```

#### `update_update_informations`

```python
update_update_informations()
```

```text
update all update informations, called at each modification of the class
```

#### `activate`

```python
activate()
```

```text
activate the class
```

Renvoie : bool

#### `disable`

```python
disable()
```

```text
disable the class
```

Renvoie : bool

#### `to_dict`

```python
to_dict(excludeChecksum: bool = False)
```

```text
trans type class to dict
(excludeChecksum: True for a dict without the checksum)
```

Renvoie : dict ({} if the class is not conform)

#### `restore_informations`

```python
restore_informations(data: dict)
```

```text
restore the saved informations of the class, called by __init_from_dict__ after the creation of the class
(nothing to restore for the basic classes: the __init__ has received all the attributes)

a class which searches its informations (on the disk, on the computer...) writes its own restore_informations
```

Renvoie : bool

#### `restore_identity`

```python
restore_identity(data: dict)
```

```text
restore the uuid and the datetimes of the class from a dict
(a saved class which is loaded must be the same class, not a new one)
```

Renvoie : bool (True if the uuid is restored)

#### `from_dict`

```python
from_dict(data: dict)
```

```text
set the class from dict, the class does not change if a data is bad
```

Renvoie : bool

#### `to_json`

```python
to_json()
```

```text
trans type class in json data
```

Renvoie : json data (str) ("{}" if the class is not conform)

#### `from_json`

```python
from_json(jsonData)
```

```text
set the class from json data
```

Renvoie : bool

#### `to_bytes`

```python
to_bytes()
```

```text
trans type class in bytes, used for send the class to another program
```

Renvoie : bytes data (b"{}" if the class is not conform)

#### `from_bytes`

```python
from_bytes(bytesData: bytes)
```

```text
set the class from bytes data
```

Renvoie : bool

#### `diff`

```python
diff(other)
```

```text
compare two instances of the same class and get the differences
```

Renvoie : dict ({name of the attribute: {"old": value of this instance, "new": value of the other instance}}, {} without difference)

#### `clone`

```python
clone(readOnly: bool = None)
```

```text
clone the class: same content, new uuid and new datetimes
```

Renvoie : class instance (False if the class is not conform)

## ClassRegistry

Fichier : [`classes/registries/classRegistry.py`](../../../classes/registries/classRegistry.py) · Hérite de : `MainClass`

```text
class which gives a class of the core or of a mod from its name:
a program receives the text "RamAlmostFull", the registry gives the class RamAlmostFull

    the classes of the core have nothing to write here:
        the registry reads the names of the files of the folder "classes" when it is created
        a new class is known as soon as its file exists, if the file has the same name as the class (ram.py -> Ram)
        the file of a class is loaded only when the class is asked for the first time

    the classes of the mods are added with register_class

    a name which is not in the registry is always refused
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `coreClassesPaths` | non | python paths of the classes of the core, found automatically (dict ({name of the class: path})) |
| `modClasses` | non | classes added by the mods (dict ({name of the class: class})) |
| `classesNames` | non | names of all the known classes, in alphabetical order (list(str)) |
| `classesCount` | non | number of known classes (int) |
| `modClassesCount` | non | number of classes added by the mods (int) |

**Méthodes ajoutées par cette classe**

#### `get_registry_name` *(statique)*

```python
get_registry_name(name: str)
```

```text
get the name used by the registry for a class: its first letter is always a capital letter
(the className of MainClass is "mainClass", and the file of Ram is ram.py: the registry finds them too)

    examples:
        "Ram" -> "Ram"
        "mainClass" -> "MainClass"
```

Renvoie : str ("" if the name is not usable)

#### `find_core_classes_paths` *(statique)*

```python
find_core_classes_paths()
```

```text
find the classes of the core: it reads the names of the files, without loading them

    example:
        classes/monitors/monitor.py -> {"Monitor": "classes.monitors.monitor"}
```

Renvoie : dict ({name of the class: python path of its file})

#### `have_class`

```python
have_class(name: str)
```

```text
check if a name is known by the registry
```

Renvoie : bool

#### `register_class`

```python
register_class(modClass: type, replaceClass: bool = False)
```

```text
add the class of a mod, its name in the registry is the name of the class
(replaceClass: True for replace a known class by the one of the mod, which must inherit of the replaced class)

    example:
        class RainDetected(Event):
            ...

        registry.register_class(RainDetected)
```

Renvoie : bool (False if the registry is locked, if the class is not conform, or if the name is already used)

#### `unregister_class`

```python
unregister_class(name: str)
```

```text
remove the class of a mod
(a class of the core can not be removed, and if the mod replaced it, the class of the core comes back)
```

Renvoie : bool (False if the registry is locked, or if no mod added this name)

#### `get_class`

```python
get_class(name: str)
```

```text
get a class from its name
(the class of a mod is searched first: it can replace a class of the core)

    example:
        registry.get_class("Ram") -> class Ram
```

Renvoie : class (None if the name is unknown, or if the file of the class can not be loaded)

#### `get_class_name`

```python
get_class_name(instance: MainClass)
```

```text
get the name to send with an instance: the other program gives it to its own registry
(safer than className: the class of a mod which does not change its className has the one of its mother)
```

Renvoie : str ("" if the class of the instance is unknown)

#### `search_classes_names`

```python
search_classes_names(text: str)
```

```text
get the names which contain a text, capital letters or not

    example:
        registry.search_classes_names("ramalmost") -> ["RamAlmostFull"]
```

Renvoie : list(str) (in alphabetical order)

#### `create_instance_from_dict`

```python
create_instance_from_dict(data: dict, name: str = '', awaitedClass: type = <class 'MainClass'>)
```

```text
build again an instance from its dict (given by to_dict), with the good class
(name: name given by get_class_name, "" for use the className written in the dict)
(awaitedClass: any other class is refused, example: Event for accept only the events and the errors)

    example:
        registry.create_instance_from_dict(ram.to_dict()) -> the same ram
```

Renvoie : class instance (None if the class is unknown, not awaited, or if a data is bad)

## Tool

Fichier : [`classes/tools/tool.py`](../../../classes/tools/tool.py) · Hérite de : `MainClass`

```text
class contained all basic information/functionality of all tool of the core:
```

**Paramètres de création ajoutés par cette classe**

- `toolId: int = 0`
- `toolType: str = 'tool'`
- `toolName: str = 'tool'`
- `toolVersion: str = '1.0.0'`
- `toolConfig: dict = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `toolId` | oui | id of the tool (int) |
| `toolType` | oui | category/type of the tool (str) |
| `toolName` | oui | name of the tool (str) |
| `toolVersion` | oui | version of the tool (str) |
| `toolConfig` | oui | configuration dictionary of the tool (dict) |

**Méthodes ajoutées par cette classe**

#### `merge_config` *(statique)*

```python
merge_config(currentConfig: dict, newConfig: dict)
```

```text
merge newConfig into currentConfig, nested dict included
```

Renvoie : dict

#### `configure`

```python
configure(configData: dict)
```

```text
merge new configuration keys into toolConfig, nested dict included
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`
