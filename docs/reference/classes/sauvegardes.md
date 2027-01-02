# Référence : Sauvegardes

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`Backup`](#backup) · [`BackupManager`](#backupmanager)

## Backup

Fichier : [`classes/backups/backup.py`](../../../classes/backups/backup.py) · Hérite de : `MainClass`

```text
class which describes a copy of the choices of a user at a given date: its home page, the settings of a mod...:

    it is only the copy: BackupManager keeps it, and the program which created the content puts it back

    security:
        the content, the name and the owner are never in the log, in an event or in an error: they are private
        never put a password or a key in the content: it can be exported in a readable file

    example:
        backup = Backup(backupName="Avant Noël", backupContent={"items": ["widget:clock"]}, readOnly=False)
        backupManager.add_backup(backup)
```

**Paramètres de création ajoutés par cette classe**

- `backupName: str = ''`
- `backupCategory: str = 'home'`
- `backupOwner: str = ''`
- `backupDate: str = ''`
- `backupIsAutomatic: bool = False`
- `backupContent: dict = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `backupName` | oui | name chosen by the user, "" for a backup without name (str) |
| `backupCategory` | oui | what was copied: home, or the name chosen by a system or a mod (str) |
| `backupOwner` | oui | name of the user whose choices were copied, "" if they are for everybody (str) |
| `backupDate` | oui | date of the copy, in UTC (str), "" if it is unknown (str) |
| `backupIsAutomatic` | oui | allow to know if senna created it alone: the oldest automatic ones are erased (bool) |
| `backupContent` | oui | the copied choices (dict) |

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

#### `get_content_copy`

```python
get_content_copy()
```

```text
get the copied choices: the backup does not change if the program modifies what it receives
```

Renvoie : dict

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## BackupManager

Fichier : [`classes/backups/backupManager.py`](../../../classes/backups/backupManager.py) · Hérite de : `SharedElementManager`

```text
class which keeps the backups of the choices of the users, puts them back, and copies them in a file for another computer:

    the manager does not know what a content means: the program gives it, and receives it back in restore_backup

    security:
        the name, the owner and the content of a backup are never in the log, in an event or in an error
        an exported file is readable by everybody: the owner is not written in it
        an imported file comes from elsewhere: the program must check its content before using it

    example:
        manager = BackupManager.create_computer_manager(backupsDirectory)

        manager.save_backup(home, BACKUP_CATEGORY_HOME, "tetrew", "Avant Noël")
        backup = manager.get_backups(BACKUP_CATEGORY_HOME, "tetrew")[0]        # the newest one
        manager.restore_backup(backup.uuid, interface.put_home)                # put_home receives the content, and returns True if it is accepted
        manager.export_backup(backup.uuid, "/media/usb/home.senna-backup.json")
```

**Méthodes ajoutées par cette classe**

#### `create_computer_manager` *(statique)*

```python
create_computer_manager(backupsDirectory: str)
```

```text
method used by the programs for share the backups kept in a folder of this computer
(if they can not be read, nothing is kept: see is_available)
```

Renvoie : BackupManager

#### `get_backups`

```python
get_backups(category: str = '', owner: str = None, isAutomatic: bool = None)
```

```text
get the backups, the newest one first
    - category: "" for all the categories
    - owner: None for all the owners, "" for the backups without owner
    - isAutomatic: None for all the backups
```

Renvoie : list(Backup)

#### `get_backup`

```python
get_backup(backupUuid: str)
```

```text
get a backup
```

Renvoie : Backup (None if it is unknown)

#### `save_backup`

```python
save_backup(content: dict, category: str = 'home', owner: str = '', name: str = '', isAutomatic: bool = False)
```

```text
copy the choices of a user
(automatic: nothing is written if the last automatic one has the same content, and the oldest ones leave their place)
```

Renvoie : bool (False if a value is not conform or if it can not be saved)

#### `create_backup`

```python
create_backup(content: dict, category: str, owner: str, name: str, isAutomatic: bool, date: str = '')
```

```text
create a backup without keeping it (date: iso text in UTC, "" for now)
```

Renvoie : Backup (None if a value is not conform)

#### `add_backup`

```python
add_backup(backup: Backup)
```

```text
keep a backup
```

Renvoie : bool (False if it is not conform, empty, already kept, if there are too many backups, or if it can not be saved)

#### `add_automatic_backup`

```python
add_automatic_backup(backup: Backup)
```

```text
method used by save_backup for keep an automatic backup: the oldest ones of the same owner leave their place
(the new one is written before: nothing is lost if it can not be saved)
```

Renvoie : bool (True if the last one has the same content: there is nothing to keep)

#### `rename_backup`

```python
rename_backup(backupUuid: str, name: str)
```

```text
change the name of a backup
```

Renvoie : bool

#### `restore_backup`

```python
restore_backup(backupUuid: str, method)
```

```text
give back the content of a backup to the program which created it
(method: it receives a copy of the content, and returns True if it used it)
```

Renvoie : bool

#### `export_backup`

```python
export_backup(backupUuid: str, filePath: str)
```

```text
copy a backup in a readable file, for another computer: the owner is not written in it
```

Renvoie : bool (False if the backup is unknown or if the file can not be written)

#### `read_backup_file`

```python
read_backup_file(filePath: str, owner: str = '')
```

```text
read an exported file, without keeping it
```

Renvoie : Backup (None if it is not the file of a backup, if it is too long, or if it comes from a newer senna)

#### `import_backup`

```python
import_backup(filePath: str, owner: str = '', category: str = '')
```

```text
keep the backup of an exported file (category: the other ones are refused, "" for accept all of them)
```

Renvoie : Backup (None if the file is refused or if the backup can not be saved)

#### `remove_backup`

```python
remove_backup(backupUuid: str)
```

```text
remove a backup
```

Renvoie : bool (False if it is unknown or if the storage can not be written)

**Méthodes de ses mères réécrites par cette classe** : `get_element_class`, `get_max_elements_count`, `check_element_before_adding`, `get_event_classes`, `get_event_text`
