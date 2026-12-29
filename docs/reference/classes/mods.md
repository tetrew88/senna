# Référence : Mods

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`Mod`](#mod) · [`ModManager`](#modmanager) · [`ModTool`](#modtool)

## Mod

Fichier : [`classes/mods/mod.py`](../../../classes/mods/mod.py) · Hérite de : `MainClass`

```text
class mother of all the mods of senna: a mod completes or modifies a program of senna, from the inside:

    the class is used in two places:
        in the file of the user (example: mods/weather/main.py): its daughter contains the code of the mod
        in senna: it describes the mod before its authorization (the code of the user is not loaded)

    example of mod, the file main.py of the user:
        from classes.events.event import Event
        from classes.mods.mod import Mod

        class RainDetected(Event):
            pass

        class WeatherMod(Mod):
            def on_enable(self):
                self.register_class(RainDetected)
                self.write_log("the weather is ready")

            def on_disable(self):
                self.write_log("goodbye")

    example of mod which modifies a class of senna: the new class is a daughter of the replaced one, with the same name
        from classes.systems.systemComponents.systemStockages.ram import Ram as SennaRam

        class Ram(SennaRam):
            ...

        in on_enable: self.register_class(Ram, replaceClass=True)
        (senna uses the new class where it searches its classes in the ClassRegistry)

    a mod works in the program of senna: an endless loop in on_enable blocks senna, use an Application for a long or risky work
    (the sheet of the mod and its authorization are described in ModTool, its start and its end in ModManager)
```

**Paramètres de création ajoutés par cette classe**

- `modDirectory: str = ''`
- `modName: str = ''`
- `modVersion: str = '1.0.0'`
- `modAuthor: str = ''`
- `modDescription: str = ''`
- `modStartFile: str = 'main.py'`
- `modSennaVersion: str = '1.0.0'`
- `modRequiredMods: list = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `modDirectory` | non | folder of the mod (str) |
| `modName` | oui | name of the mod, the other mods use it for require this one (str) |
| `modVersion` | oui | version of the mod (str) |
| `modAuthor` | oui | author of the mod (str) |
| `modDescription` | oui | what the mod does (str) |
| `modStartFile` | oui | python file loaded, from the folder of the mod (str) |
| `modSennaVersion` | oui | minimum version of senna asked by the mod (str) |
| `modRequiredMods` | oui | names of the mods which must be enabled before this one (list(str)) |
| `modChecksum` | non | fingerprint of the files of the mod when the class was created or reloaded, "" if a file can not be read (str) |
| `modState` | non | state of the mod: disabled, enabled or crashed (str) |

**Méthodes ajoutées par cette classe**

#### `__init_from_directory__`

```python
__init_from_directory__(modDirectory: str, readOnly: bool = True)
```

```text
initialize the class from the folder of a mod: its sheet is read, its code is not executed
(cls is the class which calls the method: a daughter gives its own type)
```

Renvoie : instance of the class which calls the method (ValueError if the mod is not conform, see get\_mod\_errors of the ModTool)

#### `set_mod_state`

```python
set_mod_state(modState: str)
```

```text
method used by the ModManager for set the state of the mod
(it only changes the information: enable_mod and disable_mod of the ModManager do the work)
```

Renvoie : bool (False if the class is locked or if the state is unknown)

#### `set_class_registry`

```python
set_class_registry(classRegistry: ClassRegistry, modClasses: dict)
```

```text
method used by the ModManager for give to the mod the registry of the program, before on_enable
(modClasses: dict kept by the ModManager, register_class writes in it the classes to remove when the mod is disabled)
```

Renvoie : None

#### `on_enable`

```python
on_enable()
```

```text
work of the mod when it is enabled, written again by the user in its daughter: add its classes, prepare its files...
(senna waits for the end of the method: a long work must be done in a thread or in an Application)
```

Renvoie : None

#### `on_disable`

```python
on_disable()
```

```text
work of the mod when it is disabled, written again by the user in its daughter: save a file, stop its threads...
(also executed when the mod crashed: a part of on_enable may not be done)
```

Renvoie : None

#### `register_class`

```python
register_class(modClass: type, replaceClass: bool = False)
```

```text
add a class in the registry of the program, it is removed when the mod is disabled
(replaceClass: True for replace a class of senna by its daughter, see register_class of the ClassRegistry)
```

Renvoie : bool (False if the mod is not enabled by a ModManager or if the registry refuses the class)

#### `get_class`

```python
get_class(name: str)
```

```text
get a class from its name, even if it was added or replaced by another mod
```

Renvoie : class (None if the mod is not enabled by a ModManager or if the name is unknown)

#### `write_log`

```python
write_log(message: str, level: str = 'INFO')
```

```text
write a message in the log of the mod: data/mod.log
```

Renvoie : bool (False if the log can not be written)

#### `get_data_path`

```python
get_data_path(fileName: str)
```

```text
get the path of a file in the data folder: the only folder where the mod can write
(a file written elsewhere in the folder of the mod would remove its authorization)
```

Renvoie : str ("" if the mod has no folder or if the name is not a text)

#### `get_sheet`

```python
get_sheet()
```

```text
get the values of the sheet from the class
```

Renvoie : dict

#### `save_sheet`

```python
save_sheet()
```

```text
write the values of the class in the sheet of the mod
(the content of the mod changes: the user must authorize it again)
```

Renvoie : bool (False if the class is locked, if a value is not conform or if the file can not be written)

#### `reload`

```python
reload()
```

```text
read again the sheet and the content of the mod, when its files changed
(the code already executed does not change: disable the mod and enable it again)
```

Renvoie : bool (False if the class is locked or if the mod is not conform anymore)

#### `is_authorized`

```python
is_authorized()
```

```text
know if the exact content of the mod is authorized by the user
```

Renvoie : bool

#### `authorize`

```python
authorize()
```

```text
keep the authorization of the user, call it only when the user accepted it
(refused if a file changed since the class was created: the user must see the new content before, see reload)
```

Renvoie : bool

#### `revoke_authorization`

```python
revoke_authorization()
```

```text
remove the authorization: the mod can not be enabled again
(a mod already enabled continues: use revoke_mod_authorization of the ModManager for disable it too)
```

Renvoie : bool (False if the class is locked or if the mod was not authorized)

**Méthodes de ses mères réécrites par cette classe** : `get_restored_attributes_names`, `restore_informations`, `update`, `to_dict`, `from_dict`

## ModManager

Fichier : [`classes/mods/modManager.py`](../../../classes/mods/modManager.py) · Hérite de : `MainClass`

```text
class which authorizes, enables and disables the mods of a program:

    example of use in a program of senna:
        class MyModManager(ModManager):
            def on_event(self, event):
                # a mod crashed, a mod is not authorized...: warn the user
                print(self.get_event_text(event))

        modManager = MyModManager(modsDirectory="mods", readOnly=False)
        modManager.find_mods()
        modManager.enable_mods()

        for name in modManager.get_unauthorized_mods():
            # show modManager.get_mod(name).modAuthor, modDescription... then, only if the user accepts:
            modManager.authorize_mod(name)
            modManager.enable_mod(name)

        # a ModMonitor can find the new mods during the work of the program, see ModMonitor

        # end of the program
        modManager.disable_mods()

    rules:
        - the code of a mod is never loaded before the authorization of the user, and a changed file must be authorized again
        - a mod is enabled after the mods that it requires, and disabled before them
        - a mod which raises an error is disabled: senna continues
        - a mod which crashed, or which stopped the whole program during its start, stays disabled at the next starts, until enable_mod

    limits:
        - a mod works in the program: an endless loop in a mod blocks the program, use an Application for a risky code
        - after disable_mod, the objects already created by the mod continue to exist until the next start of the program
        - an error is blocked if the manager calls the mod (on_enable, on_disable, call_mod):
          a program which uses itself a class of a mod must catch its errors, and can give them to crash_mod
```

**Paramètres de création ajoutés par cette classe**

- `modsDirectory: str = ''`
- `logFilePath: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `modsDirectory` | oui | folder which contains the folders of the mods (str) |
| `logFilePath` | oui | path of the log of the manager (str ("": no log)) |
| `classRegistry` | non | registry where the mods add their classes, never saved (ClassRegistry) |
| `modsNames` | non | names of the known mods, in alphabetical order, never saved (list(str)) |
| `enabledModsNames` | non | names of the enabled mods, in the order of their start, never saved (list(str)) |

**Méthodes ajoutées par cette classe**

#### `set_class_registry`

```python
set_class_registry(classRegistry: ClassRegistry)
```

```text
give the registry of the program to the mods: to do before enabling them
```

Renvoie : bool (False if the manager is locked, if a mod is already enabled or if the value is not a registry)

#### `find_mods`

```python
find_mods()
```

```text
find the mods of modsDirectory, nothing of their code is executed
(the sheet of a mod already known is read again, except if it is enabled)
```

Renvoie : list(str) (names of the new mods)

#### `add_mod`

```python
add_mod(mod: Mod)
```

```text
add a mod to the manager, it is not enabled
(two mods can not have the same name: the second one is refused, and the refusal is an event)
```

Renvoie : bool (False if the manager is locked, if the mod is locked or if its name is empty or already used)

#### `remove_mod`

```python
remove_mod(name: str)
```

```text
remove a mod from the manager, its files and its authorization do not change
```

Renvoie : bool (False if the manager is locked, if the mod is unknown or if it is enabled)

#### `get_mod`

```python
get_mod(name: str)
```

```text
get the informations of a mod: its sheet, its state, its authorization
(the code of the user is not in this instance, see get_loaded_mod)
```

Renvoie : Mod (None if the mod is unknown)

#### `get_loaded_mod`

```python
get_loaded_mod(name: str)
```

```text
get the instance of the class written by the user
(an error in its methods is not blocked: use call_mod for call them)
```

Renvoie : daughter of Mod (None if the mod is not enabled)

#### `get_last_crash`

```python
get_last_crash(name: str)
```

```text
get the last crash of a mod since the start of the program, a ModMonitor reads it
(the event stays after a new start of the mod, compare it with the previous one for know if it is another crash)
```

Renvoie : ModCrashed (None if the mod did not crash)

#### `get_unauthorized_mods`

```python
get_unauthorized_mods()
```

```text
get the mods to show to the user: they are not authorized yet, or a file changed since
```

Renvoie : list(str) (names of the mods, in alphabetical order)

#### `get_required_mods`

```python
get_required_mods(name: str)
```

```text
get all the mods required by a mod, and those required by them
(the names are given even if the mods are not found)
```

Renvoie : list(str)

#### `get_enable_order`

```python
get_enable_order(name: str)
```

```text
get the order in which the mods must be enabled: a mod is always after those that it requires

    example:
        "garden" requires "weather" -> ["weather", "garden"]
```

Renvoie : list(str) (\[\] if a mod is not found, or if two mods require each other)

#### `get_enable_errors`

```python
get_enable_errors(name: str)
```

```text
know why a mod can not be enabled, for tell it to the user
(the mods that it requires are checked too, nothing of their code is executed)
```

Renvoie : list(str) (\[\] if the mod can be enabled)

#### `authorize_mod`

```python
authorize_mod(name: str, modChecksum: str = '')
```

```text
keep the authorization of the user, call it only when the user accepted it
(the mod is not enabled by the method, see enable_mod)
    - modChecksum: modChecksum of the mod when it was shown to the user, to give if a ModMonitor is used:
      the monitor reads again the changed files, the user must never authorize files that he did not see
    - "": the files must be those read by the last find_mods
```

Renvoie : bool (False if the manager is locked, if the mod is unknown or if its files are not those shown to the user)

#### `revoke_mod_authorization`

```python
revoke_mod_authorization(name: str)
```

```text
remove the authorization of a mod: it is disabled, with the mods which require it
```

Renvoie : bool (False if the manager is locked, if the mod is unknown or if it was not authorized)

#### `enable_mods`

```python
enable_mods()
```

```text
enable all the mods at the start of the program, except:
    - the mods which are not authorized: an event tells it for each one
    - the mods disabled by the user, or crashed the last time
```

Renvoie : list(str) (names of the mods enabled by the method)

#### `is_mod_stopped`

```python
is_mod_stopped(name: str)
```

```text
method used by enable_mods for know if a required mod must stay disabled: the user disabled it, or it crashed the last time
```

Renvoie : bool (False if the mod is unknown or not authorized: enable\_mod gives then the good error)

#### `enable_mod`

```python
enable_mod(name: str)
```

```text
enable a mod, after the mods that it requires: their code is loaded, then their on_enable is executed
(the mod will also be enabled at the next starts of the program)
```

Renvoie : bool (False if the mod can not be enabled: an event tells why, see also get\_enable\_errors)

#### `load_mod`

```python
load_mod(name: str)
```

```text
method used by enable_mod for load the code of a mod and execute its on_enable: an error of the mod never leaves the method
```

Renvoie : bool (False if the mod is not enabled)

#### `disable_mods`

```python
disable_mods()
```

```text
disable all the mods at the end of the program: their on_disable is executed
(they will be enabled again at the next start)
```

Renvoie : bool (False if the manager is locked)

#### `disable_mod`

```python
disable_mod(name: str)
```

```text
disable a mod, after the mods which require it
(it stays disabled at the next starts of the program, until enable_mod)
(the objects already created by the mod continue to exist: only a new start of the program removes everything)
```

Renvoie : bool (False if the manager is locked, if the mod is unknown or if it is not enabled)

#### `stop_requiring_mods`

```python
stop_requiring_mods(name: str)
```

```text
disable the mods which require another one, before it
(they will be enabled again at the next start, if the other one is)
```

Renvoie : None

#### `stop_mod`

```python
stop_mod(name: str)
```

```text
method used by the disable methods for execute the on_disable of a mod and remove its classes
(after an error in on_disable, the mod is disabled too)
```

Renvoie : None

#### `unload_mod`

```python
unload_mod(name: str, modState: str)
```

```text
forget the instance of a mod and remove its classes from the registry
```

Renvoie : None

#### `set_state`

```python
set_state(name: str, modState: str)
```

```text
set the state of a mod, in its informations and in the instance of the user
```

Renvoie : None

#### `remove_mod_classes`

```python
remove_mod_classes(name: str)
```

```text
remove the classes of a mod from the registry, the replaced classes come back
(a locked registry keeps them until the next start of the program: a message tells it in the log)
```

Renvoie : bool (False if a class can not be removed)

#### `call_mod`

```python
call_mod(name: str, methodName: str, *values)
```

```text
call a method of a mod: if it raises an error, senna continues and the mod is disabled
(example: a graphical application can ask to each mod its pages)

    example:
        pages = modManager.call_mod("weather", "get_pages")
```

Renvoie : value given by the method (None if the mod is not enabled, if it has not this method or if it crashed)

#### `crash_mod`

```python
crash_mod(name: str, error: BaseException, modAction: str = '')
```

```text
method used when a mod raises an error: the mod is disabled, with the mods which require it, and an event tells it
(the program can call it when it catches itself the error of a class of a mod)
(the text of the error is only written in the log of the mod: it can contain private informations)
(the mod stays disabled at the next starts of the program, until enable_mod)
```

Renvoie : bool (False if the manager is locked, if the mod is not enabled or if error is not an error)

#### `on_event`

```python
on_event(event: Event)
```

```text
method called for each event and each error of the mods: written again for react to them (warn the user, ask an authorization...)

    example:
        class MyModManager(ModManager):
            def on_event(self, event):
                if isinstance(event, ModCrashed):
                    print(event.targetModName)
```

Renvoie : None

#### `get_event_classes`

```python
get_event_classes()
```

```text
get the classes of the events of the manager
(imported here and not at the beginning of the file: they are loaded only if the program uses mods)
```

Renvoie : dict ({name of the operation: class of the event})

#### `get_event_text`

```python
get_event_text(event: Event)
```

```text
get the text of an event written in the log
```

Renvoie : str

#### `get_event_log_level`

```python
get_event_log_level(event: Event)
```

```text
get the level of an event in the log
```

Renvoie : str (see LOG\_LEVELS)

#### `emit_event`

```python
emit_event(event: Event)
```

```text
write an event in the log, then give it to on_event
(an error in on_event never stops the manager: it is only written in the log)
```

Renvoie : bool (False if on\_event failed)

#### `emit_mod_event`

```python
emit_mod_event(operation: str, mod: Mod, subEvent: str = '', **values)
```

```text
create an event about a mod and emit it
(operation: key of get_event_classes, example: "enabled")
(mod: None if the mod is unknown)
```

Renvoie : bool

#### `write_log`

```python
write_log(message: str, level: str = 'INFO')
```

```text
write a message in the log of the manager
(the folder of the log is created if it does not exist, and a log too big becomes an archive)
```

Renvoie : bool (False if the manager has no log, or if the log can not be written)

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## ModTool

Fichier : [`classes/tools/modTools/modTool.py`](../../../classes/tools/modTools/modTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functionality of a mod tool: find, check, authorize and load the mods:

    folder of a mod:
        mods/
            weather/
                mod.json    (sheet of the mod)
                main.py     (class of the user, daughter of Mod)
                data/       (files written by the mod: created at its first message)

    example of sheet, only the name is mandatory:
        {
            "name": "weather",
            "version": "1.0.0",
            "author": "tetrew",
            "description": "add the weather to senna",
            "startFile": "main.py",
            "sennaVersion": "1.0.0",
            "requiredMods": ["garden"]
        }

        sennaVersion: minimum version of senna asked by the mod
        requiredMods: names of the mods which must be enabled before this one

    authorization of a mod:
        a mod is python code executed in senna: it can do all that senna can do, the user must authorize it before its first start
            - the authorization is given for the exact content of the folder: if a file changes, senna asks again
            - only the data folder can change freely: its python files can not be imported
            - the links (symlink, junction) are refused: the content could be changed elsewhere
            - the authorizations are kept in the folder of the user, outside of the mods

    import of another file of the mod, always with a dot:
        from .helper import HELP
```

**Méthodes ajoutées par cette classe**

#### `is_mod_conform` *(statique)*

```python
is_mod_conform(modDirectory: str)
```

```text
know if a folder contains a conform mod, see get_mod_errors for know what is wrong
```

Renvoie : bool

#### `is_senna_version_sufficient` *(statique)*

```python
is_senna_version_sufficient(awaitedVersion: str, sennaVersion: str = '0')
```

```text
know if the version of senna is recent enough for a mod
(the numbers are compared one by one: "1.10.0" is more recent than "1.9.0", and "1.0" is the same as "1.0.0")
```

Renvoie : bool (False if a version is not conform)

#### `find_mods` *(statique)*

```python
find_mods(directory: str)
```

```text
find the mods of a folder which are conform, each one is in its own subfolder
(a found mod is not authorized, and nothing of its code is executed)
```

Renvoie : list of str (sorted paths of the folders, \[\] if nothing is found)

#### `find_refused_mods` *(statique)*

```python
find_refused_mods(directory: str)
```

```text
find the mods of a folder which are not conform, get_mod_errors gives the reasons
```

Renvoie : list of str (sorted paths of the folders, \[\] if nothing is found)

#### `find_sheet_directories` *(statique)*

```python
find_sheet_directories(directory: str)
```

```text
method used by the find methods for get the subfolders which contain a sheet, conform or not
```

Renvoie : list of str (sorted paths of the folders)

#### `get_sheet_errors` *(statique)*

```python
get_sheet_errors(sheet: dict)
```

```text
know what is wrong in a sheet, for help the author of the mod
(the values are not written in the texts, only their names)
```

Renvoie : list of str (\[\] if the sheet is conform)

#### `get_mod_errors` *(statique)*

```python
get_mod_errors(modDirectory: str)
```

```text
know why a mod is not conform, for help its author
```

Renvoie : list of str (\[\] if the mod is conform)

#### `get_mod_checksum` *(statique)*

```python
get_mod_checksum(modDirectory: str)
```

```text
get the fingerprint of all the files of a mod: it changes if a file is added, removed, renamed or modified
(same rules as an application: the data folder is not read, and the links are refused)
```

Renvoie : str ("" if the folder is empty, if a file can not be read or if there is a link)

#### `get_mod_files_state` *(statique)*

```python
get_mod_files_state(modDirectory: str)
```

```text
method used by the monitors for know quickly if a file of a mod changed: only the names, the sizes and the dates are read
(it never replaces get_mod_checksum for an authorization: the date of a file can be modified by a program)
```

Renvoie : str ("" if the folder is empty, if a folder can not be read or if there is a link)

#### `get_mod_file_path` *(statique)*

```python
get_mod_file_path(modDirectory: str, fileName: str)
```

```text
get the path of a file of the data folder of a mod (the file does not need to exist)
```

Renvoie : str ("" if a value is not conform)

#### `get_module_name` *(statique)*

```python
get_module_name(modDirectory: str)
```

```text
get the python name given to the code of a mod: it is different for each folder
(two mods can then have a file with the same name, and "json.py" in a mod never replaces the json of python)
```

Renvoie : str

#### `get_authorizations_path` *(statique)*

```python
get_authorizations_path()
```

```text
get the path of the file which keeps the authorizations
    - the path chosen with set_authorizations_path
    - or a file in the folder of the user: a mod copied on the computer can not contain its own authorization
```

Renvoie : str

#### `get_authorization_name` *(statique)*

```python
get_authorization_name(modDirectory: str)
```

```text
get the name of a mod in the file of the authorizations: the complete path of its folder
```

Renvoie : str ("" if the path is not conform)

#### `get_authorized_checksum` *(statique)*

```python
get_authorized_checksum(modDirectory: str)
```

```text
get the checksum authorized by the user for a mod
```

Renvoie : str ("" if the mod is not authorized)

#### `set_authorizations_path` *(statique)*

```python
set_authorizations_path(path: str)
```

```text
choose the file which keeps the authorizations, "" for the file in the folder of the user
(to do at the start of the program, never choose a file inside the folder of the mods)
```

Renvoie : bool (False if the path is not conform)

#### `complete_sheet` *(statique)*

```python
complete_sheet(sheet: dict)
```

```text
keep the known values of a sheet, and add the basic value of the missing ones
```

Renvoie : dict

#### `read_mod_sheet` *(statique)*

```python
read_mod_sheet(modDirectory: str)
```

```text
read the sheet of a mod, with the basic value of the missing ones
```

Renvoie : dict ({} if the mod is not conform)

#### `write_mod_sheet` *(statique)*

```python
write_mod_sheet(modDirectory: str, sheet: dict)
```

```text
write the sheet of a mod, the other values already in the file are kept
(the content of the mod changes: the user must authorize it again)
```

Renvoie : bool (False if the sheet is not conform or if the file can not be written)

#### `is_mod_authorized` *(statique)*

```python
is_mod_authorized(modDirectory: str)
```

```text
know if the exact content of a mod is authorized by the user
```

Renvoie : bool

#### `authorize_mod` *(statique)*

```python
authorize_mod(modDirectory: str, checksum: str)
```

```text
keep the authorization of the user, call it only when the user accepted it
(checksum: content shown to the user, see get_mod_checksum: if a file changed since, the authorization is refused)
(an authorized mod is enabled at the next starts of senna, see set_mod_enabled_at_start)
```

Renvoie : bool (False if the mod is not conform, if its content changed or if the file can not be written)

#### `revoke_mod_authorization` *(statique)*

```python
revoke_mod_authorization(modDirectory: str)
```

```text
remove the authorization of a mod: it can not be enabled again
```

Renvoie : bool (False if it was not authorized or if the file can not be written)

#### `is_mod_enabled_at_start` *(statique)*

```python
is_mod_enabled_at_start(modDirectory: str)
```

```text
know if a mod must be enabled when senna starts
(False if the user disabled it, or if it crashed the last time)
```

Renvoie : bool (False if the mod is not authorized)

#### `set_mod_enabled_at_start` *(statique)*

```python
set_mod_enabled_at_start(modDirectory: str, isEnabledAtStart: bool)
```

```text
choose if a mod must be enabled when senna starts, its authorization does not change
```

Renvoie : bool (False if the mod is not authorized or if the file can not be written)

#### `read_authorizations` *(statique)*

```python
read_authorizations()
```

```text
read all the authorizations: {path of the folder: {"checksum": authorized checksum, "isEnabledAtStart": bool}}
```

Renvoie : dict ({} if the file does not exist or if it is damaged: nothing is then authorized)

#### `write_authorizations` *(statique)*

```python
write_authorizations(authorizations: dict)
```

```text
method used by the authorization methods for write all the authorizations
```

Renvoie : bool

#### `load_mod_class` *(statique)*

```python
load_mod_class(modDirectory: str, motherClass: type)
```

```text
load the class written by the user in the start file: the code of the file is executed, in senna
(refused if the mod is not authorized, and each file is checked again just before its execution, see ModFileLoader)
(if a class of the file is the mother of another one, the daughter is taken)
(an error of the code never leaves the method, except KeyboardInterrupt: it is the user who stops senna)
```

Renvoie : dict: "modClass": class written by the user (None if it can not be loaded: the reason is in the log of the mod) "errorName": name of the error raised by the code of the mod ("" if there is no error)

#### `forget_mod_modules` *(statique)*

```python
forget_mod_modules(modDirectory: str)
```

```text
forget the code of a mod: its files are read again if it is loaded another time
(the objects already created by the mod continue to exist: only a new start of senna removes everything)
```

Renvoie : bool (False if the mod was not loaded)

#### `write_mod_log` *(statique)*

```python
write_mod_log(modDirectory: str, message: str, level: str = 'INFO')
```

```text
write a message in the log of the mod: data/mod.log
(the data folder is created if it does not exist, and a log too big becomes an archive)
```

Renvoie : bool (False if the log can not be written)
