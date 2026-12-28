# Les fichiers et les dossiers

[Sommaire](../README.md) · [Référence des outils](../reference/classes/outils-fichiers.md) · [Référence des fichiers](../reference/classes/fichiers.md)

## Deux classes pour chaque sorte de fichier

- L'**outil** agit : lire, écrire, copier, supprimer.
- L'**objet** décrit : taille, dates, permissions, empreinte. Il ne garde jamais le contenu du fichier.

| Sorte de fichier | L'outil | L'objet |
| --- | --- | --- |
| Tous | `FileTool` | `File` |
| Json | `JsonFileTool` | `JsonFile` |
| Binaire (image, zip...) | `BytesFileTool` | `BytesFile` |
| Configuration | l'outil de son format | `ConfigFile`, `JsonConfigFile`, `BytesConfigFile` |
| Journal (log) | `LogFileTool`, `JsonLogFileTool`, `BytesLogFileTool` | `LogFile`, `JsonLogFile`, `BytesLogFile` |
| Chiffré | `EncryptedFileTool`, `EncryptedLogFileTool` | `EncryptedFile`, `EncryptedConfigFile`, `EncryptedLogFile` |
| Clé secrète | `SecretKeyTool` | `SecretKeyFile` |
| Dossier | `FolderTool` | `Folder` |

```mermaid
%%{init: {"class": {"hideEmptyMembersBox": true}}}%%
classDiagram
    direction LR
    MainClass <|-- File
    MainClass <|-- Folder
    File <|-- JsonFile
    File <|-- BytesFile
    File <|-- ConfigFile
    File <|-- LogFile
    File <|-- EncryptedFile
    File <|-- SecretKeyFile
    JsonFile <|-- JsonConfigFile
    ConfigFile <|-- JsonConfigFile
    BytesFile <|-- BytesConfigFile
    ConfigFile <|-- BytesConfigFile
    EncryptedFile <|-- EncryptedConfigFile
    ConfigFile <|-- EncryptedConfigFile
    JsonFile <|-- JsonLogFile
    LogFile <|-- JsonLogFile
    BytesFile <|-- BytesLogFile
    LogFile <|-- BytesLogFile
    EncryptedFile <|-- EncryptedLogFile
    LogFile <|-- EncryptedLogFile
```

Une classe peut avoir deux mères : `JsonConfigFile` est à la fois un fichier json et un fichier de configuration.

## Agir : FileTool

```python
from classes.tools.fileTools.fileTool import FileTool

FileTool.write_file("notes.txt", "première ligne\n")
FileTool.append_file("notes.txt", "deuxième ligne\n")
print(FileTool.read_file("notes.txt"))

print(FileTool.copy_file("notes.txt", "copie.txt"))     # True
print(FileTool.copy_file("notes.txt", "copie.txt"))     # False : la copie existe déjà
print(FileTool.copy_file("notes.txt", "copie.txt", overwrite=True))     # True

FileTool.rename_file("copie.txt", "archive.txt")
FileTool.delete_file("archive.txt")
FileTool.delete_file("notes.txt")
```

> `write_file` remplace un fichier existant par défaut. Pour l'interdire : `overwrite=False`. Pour copier, déplacer ou renommer, c'est l'inverse : rien n'est remplacé sans `overwrite=True`.

| Pour | Méthodes |
| --- | --- |
| Lire et écrire | `read_file`, `write_file`, `append_file` |
| Déplacer | `copy_file`, `move_file`, `rename_file`, `delete_file` |
| Connaître | `file_exists`, `get_file_size`, `get_file_name`, `get_file_extension`, `get_file_directory`, `get_file_permissions`, `get_file_checksum`, `get_file_metadata` |
| Les dates | `get_file_creation_datetime`, `get_file_modification_datetime`, `get_file_access_datetime` |
| Les droits | `is_file_readable`, `is_file_writable`, `is_file_executable`, `is_file_symlink` |

## Décrire : File

```python
from classes.tools.fileTools.fileTool import FileTool
from classes.utils.files.file import File

FileTool.write_file("notes.txt", "bonjour")

file = File(filePath="notes.txt", readOnly=False)
print(file.fileExists, file.fileName, file.fileExtension, file.fileSize)

FileTool.append_file("notes.txt", " tout le monde")
print(file.fileSize)        # 7 : l'objet est une photo, il n'a pas bougé

file.refresh()
print(file.fileSize)        # 21
```

Pour un très gros fichier, `includeChecksum=False` évite de lire tout son contenu pour calculer son empreinte.

## Json

```python
from classes.tools.fileTools.jsonFileTool import JsonFileTool
from classes.utils.files.jsonFile import JsonFile

JsonFileTool.write_json_file("maison.json", {"salon": {"lampe": "allumée", "volet": "ouvert"}})
JsonFileTool.update_json_file("maison.json", {"salon": {"volet": "fermé"}})

print(JsonFileTool.read_json_file("maison.json"))
# {'salon': {'lampe': 'allumée', 'volet': 'fermé'}}

file = JsonFile(filePath="maison.json")
print(file.jsonIsValid, file.jsonRootType, file.jsonKeys)       # True object ['salon']
```

En cas d'échec, `read_json_file` renvoie `False`. Mais `false` est aussi un json correct ! Pour ne pas confondre les deux, donne ta propre valeur d'échec :

```python
from classes.tools.fileTools.jsonFileTool import JsonFileTool

data = JsonFileTool.read_json_file("inconnu.json", defaultValue=None)

if data is None:
    print("le fichier n'a pas pu être lu")
```

## Fichiers binaires

`BytesFile` reconnaît le vrai format d'un fichier grâce à ses premiers octets, même si son extension est fausse.

```python
from classes.tools.fileTools.bytesFileTool import BytesFileTool
from classes.utils.files.bytesFile import BytesFile

BytesFileTool.write_bytes_file("photo.txt", b"\x89PNG\r\n\x1a\n" + bytes(20))

file = BytesFile(filePath="photo.txt")
print(file.bytesFormat, file.bytesIsBinary)     # png True
```

## Configuration

`ConfigFile` trouve le format avec le nom du fichier : json, ini, toml, env (yaml est reconnu, mais pas lu). Il donne les **noms** des clés, jamais leurs valeurs. Tu peux lui dire quelles clés sont obligatoires.

```python
from classes.tools.fileTools.jsonFileTool import JsonFileTool
from classes.utils.files.configFiles.jsonConfigFile import JsonConfigFile

JsonFileTool.write_json_file("config.json", {"nom": "cuisine"})

config = JsonConfigFile(filePath="config.json", configRequiredKeys=["nom", "port"])
print(config.configIsValid)         # True : le fichier se lit
print(config.configIsComplete)      # False : il manque une clé
print(config.configMissingKeys)     # ['port']

# les valeurs se lisent avec l'outil
values = JsonFileTool.read_json_file("config.json")
print(values["nom"])                # cuisine
```

## Journaux (logs)

Un journal garde une ligne par entrée : une date en UTC, un niveau, une source, un message.

```python
from classes.tools.fileTools.logFileTools.logFileTool import LogFileTool
from classes.utils.files.logFiles.logFile import LogFile

LogFileTool.append_log_entry("maison.log", "démarrage")
LogFileTool.append_log_entry("maison.log", "le capteur ne répond pas", level="ERROR", sourceName="cuisine")

for entry in LogFileTool.read_log_entries("maison.log", minimumLevel="WARNING"):
    print(entry["level"], entry["sourceName"], entry["message"])    # ERROR cuisine le capteur ne répond pas

file = LogFile(filePath="maison.log")
print(file.logEntryCount, file.logLevelCounts["ERROR"])             # 2 1
```

Les niveaux, du moins grave au plus grave : `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`.

Les filtres de `read_log_entries` : `minimumLevel`, `startDatetime`, `endDatetime`, `sourceName`, `searchedMessage`, `maxEntries`.

### La rotation

Un journal ne doit pas remplir le disque. `rotate_log_file` le transforme en archive, et la prochaine entrée crée un nouveau journal.

```mermaid
flowchart LR
    a["maison.log"] -->|devient| b["maison.1.log"]
    b -->|devient| c["maison.2.log"]
    c -->|"devient..."| d["maison.5.log"]
    d --> e["supprimée"]
```

```python
from classes.tools.fileTools.logFileTools.logFileTool import LogFileTool

LogFileTool.append_log_entry("maison.log", "une entrée")

if LogFileTool.is_log_rotation_needed("maison.log", maxSize=10):
    LogFileTool.rotate_log_file("maison.log", maxArchives=5)

print(LogFileTool.get_log_archives("maison.log"))
```

Les moniteurs, le serveur, le client et les applications font cette rotation tout seuls à partir de 5 Mo.

### Quel journal choisir ?

| Outil | Une ligne contient | À choisir quand |
| --- | --- | --- |
| `LogFileTool` | du texte séparé par des tabulations | c'est le cas normal |
| `JsonLogFileTool` | un objet json, avec un `extraData` possible | un autre programme doit lire le journal |
| `BytesLogFileTool` | un message en octets | le message n'est pas du texte |
| `EncryptedLogFileTool` | une entrée chiffrée | personne d'autre ne doit pouvoir le lire |

## Dossiers

```python
from classes.tools.folderTools.folderTool import FolderTool
from classes.tools.fileTools.fileTool import FileTool
from classes.utils.folders.folder import Folder

FolderTool.create_folder("photos/2026/noel", createParents=True)
FileTool.write_file("photos/2026/liste.txt", "sapin")

print(FolderTool.get_folder_files("photos", recursive=True))

folder = Folder(folderPath="photos")
print(folder.folderFileCount, folder.folderSubfolderCount, folder.folderSize)       # 1 2 5

print(FolderTool.delete_folder("photos"))                           # False : il n'est pas vide
print(FolderTool.delete_folder("photos", deleteContent=True))       # True
```

`FolderTool` évite les catastrophes :

- un dossier plein n'est supprimé qu'avec `deleteContent=True` ;
- la racine d'un disque, ton dossier personnel et ceux qui le contiennent ne sont jamais supprimés, déplacés ou renommés ;
- un dossier dans lequel un autre disque est branché n'est pas supprimé ;
- un lien n'est jamais suivi pendant une recherche : pas de boucle sans fin.

Pour un très gros dossier, `Folder(folderPath=..., includeContent=False)` évite de tout parcourir.

## Fichiers chiffrés

Ils sont expliqués dans la page [Sécurité](securite.md#chiffrer-des-fichiers).
