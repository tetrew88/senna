# Référence : Fichiers et dossiers

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`File`](#file) · [`Folder`](#folder) · [`BytesFile`](#bytesfile) · [`ConfigFile`](#configfile) · [`EncryptedFile`](#encryptedfile) · [`JsonFile`](#jsonfile) · [`LogFile`](#logfile) · [`BytesConfigFile`](#bytesconfigfile) · [`BytesLogFile`](#byteslogfile) · [`EncryptedConfigFile`](#encryptedconfigfile) · [`EncryptedLogFile`](#encryptedlogfile) · [`JsonConfigFile`](#jsonconfigfile) · [`JsonLogFile`](#jsonlogfile)

## File

Fichier : [`classes/utils/files/file.py`](../../../classes/utils/files/file.py) · Hérite de : `MainClass`

```text
class contained all informations of a file of the disk, searched with the FileTool:
```

**Paramètres de création ajoutés par cette classe**

- `filePath: str = ''`
- `includeChecksum: bool = True`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `includeChecksum` | oui | allow to know if the content of the file is read for compute fileChecksum at the next search (bool) |
| `filePath` | oui | absolute path of the file, the link itself if the file is a symbolic link (str) |
| `fileRealPath` | non | real path of the file, target of the link if the file is a symbolic link (str) |
| `fileDirectory` | non | path of the parent directory of the file (str) |
| `fileName` | non | name of the file with the extension (str) |
| `fileBaseName` | non | name of the file without the extension (str) |
| `fileExtension` | non | extension of the file (str) |
| `fileSize` | non | size of the file in bytes, -1 if the file is not found (int) |
| `filePermissions` | non | octal permissions of the file, "" if the file is not found (str) |
| `fileChecksum` | non | SHA-256 checksum of the content of the file, "" if not computed (str) |
| `fileExists` | non | allow to know if the file was found on the disk (bool) |
| `fileIsReadable` | non | allow to know if the file is readable (bool) |
| `fileIsWritable` | non | allow to know if the file is writable (bool) |
| `fileIsExecutable` | non | allow to know if the file is executable (bool) |
| `fileIsSymlink` | non | allow to know if the file is a symbolic link (bool) |
| `fileCreationDatetime` | non | creation datetime of the file (on Linux: last change of the metadata if the system does not give the creation), in UTC (datetime or None) |
| `fileModificationDatetime` | non | datetime of the last modification of the file, in UTC (datetime or None) |
| `fileAccessDatetime` | non | datetime of the last access of the file, in UTC (datetime or None) |
| `fileCreationDatetimeIsoFormat` | non | (str) |
| `fileModificationDatetimeIsoFormat` | non | (str) |
| `fileAccessDatetimeIsoFormat` | non | (str) |

**Méthodes ajoutées par cette classe**

#### `normalize_path` *(statique)*

```python
normalize_path(filePath: str)
```

```text
get the absolute path of a file without follow the link
(FileTool.get_file_path give the path of the target of the link)
```

Renvoie : str

#### `search_file_informations` *(statique)*

```python
search_file_informations(filePath: str, includeChecksum: bool = True)
```

```text
search all the informations of a file on the disk with the FileTool
```

Renvoie : dict

#### `restore_file_informations`

```python
restore_file_informations(data: dict)
```

```text
set the informations of the file from a dict, without search on the disk
```

Renvoie : bool

#### `refresh`

```python
refresh()
```

```text
search again the informations of the file on the disk
```

Renvoie : bool (True if the search was done, fileExists allow to know if the file was found)

**Méthodes de ses mères réécrites par cette classe** : `get_restored_attributes_names`, `restore_informations`, `update`, `to_dict`, `from_dict`

## Folder

Fichier : [`classes/utils/folders/folder.py`](../../../classes/utils/folders/folder.py) · Hérite de : `MainClass`

```text
class contained all informations of a folder of the disk, searched with the FolderTool:
```

**Paramètres de création ajoutés par cette classe**

- `folderPath: str = ''`
- `includeContent: bool = True`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `includeContent` | oui | allow to know if all the subfolders are read for compute the size and the counts at the next search, False avoids a long search on a very big folder (bool) |
| `folderPath` | oui | absolute path of the folder, the link itself if the folder is a link (str) |
| `folderRealPath` | non | real path of the folder, target of the link if the folder is a link (str) |
| `folderParentDirectory` | non | path of the parent directory of the folder (str) |
| `folderName` | non | name of the folder, "" for the root of a disk (str) |
| `folderPermissions` | non | octal permissions of the folder, "" if the folder is not found (str) |
| `folderExists` | non | allow to know if the folder was found on the disk (bool) |
| `folderIsReadable` | non | allow to know if the content of the folder can be listed (bool) |
| `folderIsWritable` | non | allow to know if the folder is writable (bool) |
| `folderIsTraversable` | non | allow to know if the elements of the folder can be reached (bool) |
| `folderIsLink` | non | allow to know if the folder is a symbolic link or a Windows junction (bool) |
| `folderIsEmpty` | non | allow to know if the folder contains nothing, False if the folder is not found or not readable (bool) |
| `folderSize` | non | size in bytes of all the files of the folder, at all the levels, -1 if the content is not analyzed (int) |
| `folderFileCount` | non | number of files of the folder, at all the levels, -1 if the content is not analyzed (int) |
| `folderSubfolderCount` | non | number of subfolders of the folder, at all the levels, -1 if the content is not analyzed (int) |
| `folderContentIsComplete` | non | allow to know if all the content was analyzed, False if an element could not be read (the size and the counts are then a minimum) or if the content is not analyzed (bool) |
| `folderCreationDatetime` | non | creation datetime of the folder (on Linux: last change of the metadata if the system does not give the creation), in UTC (datetime or None) |
| `folderModificationDatetime` | non | datetime of the last modification of the folder, in UTC (datetime or None) |
| `folderAccessDatetime` | non | datetime of the last access of the folder, in UTC (datetime or None) |
| `folderCreationDatetimeIsoFormat` | non | (str) |
| `folderModificationDatetimeIsoFormat` | non | (str) |
| `folderAccessDatetimeIsoFormat` | non | (str) |

**Méthodes ajoutées par cette classe**

#### `search_folder_informations` *(statique)*

```python
search_folder_informations(folderPath: str, includeContent: bool = True)
```

```text
search all the informations of a folder on the disk with the FolderTool
```

Renvoie : dict

#### `restore_folder_informations`

```python
restore_folder_informations(data: dict)
```

```text
set the informations of the folder from a dict, without search on the disk
```

Renvoie : bool

#### `refresh`

```python
refresh()
```

```text
search again the informations of the folder on the disk
```

Renvoie : bool (True if the search was done, folderExists allow to know if the folder was found)

**Méthodes de ses mères réécrites par cette classe** : `get_restored_attributes_names`, `restore_informations`, `update`, `to_dict`, `from_dict`

## BytesFile

Fichier : [`classes/utils/files/bytesFile.py`](../../../classes/utils/files/bytesFile.py) · Hérite de : `File`

```text
class contained all informations of a bytes file of the disk, searched with the FileTool and the BytesFileTool:
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `bytesIsAnalyzed` | non | allow to know if the beginning of the file was read, False if the file is not found or not readable (bool) |
| `bytesFormat` | non | format recognized with the first bytes, whatever the extension (png, pdf, zip, exe...: see BYTES\_FORMAT\_SIGNATURES), "" if the format is not recognized (str) |
| `bytesIsBinary` | non | allow to know if the content is binary, False for a text, an empty file or a file not analyzed (bool) |

**Méthodes ajoutées par cette classe**

#### `read_bytes_sample` *(statique)*

```python
read_bytes_sample(filePath: str, defaultValue=False)
```

```text
read only the beginning of a file on the disk (BYTES_SAMPLE_SIZE bytes)
(BytesFileTool.read_bytes_file load all the content in memory)
```

Renvoie : bytes (defaultValue if the reading failed)

#### `is_bytes_binary` *(statique)*

```python
is_bytes_binary(sample: bytes)
```

```text
know if the first bytes of a file are binary
```

Renvoie : bool

#### `search_bytes_format` *(statique)*

```python
search_bytes_format(sample: bytes)
```

```text
recognize a format with the first bytes of a file
```

Renvoie : str ("" if the format is not recognized)

#### `search_bytes_informations` *(statique)*

```python
search_bytes_informations(filePath: str)
```

```text
search the informations of the content of a file on the disk, with only the beginning of the file
```

Renvoie : dict

**Méthodes de ses mères réécrites par cette classe** : `search_file_informations`, `restore_file_informations`, `to_dict`

## ConfigFile

Fichier : [`classes/utils/files/configFiles/configFile.py`](../../../classes/utils/files/configFiles/configFile.py) · Hérite de : `File`

```text
class contained all informations of a config file of the disk, whatever its format (json, ini, toml, env), searched with the FileTool and the JsonFileTool:
```

**Paramètres de création ajoutés par cette classe**

- `configRequiredKeys: list = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `configFormat` | non | format of the config found from the name of the file (json, ini, toml, env, yaml), "" if the format is not known (str) |
| `configIsValid` | non | allow to know if the keys of the config can be read in its format, always False for yaml (no reader in python) (bool) |
| `configKeys` | non | name of the keys of the root in the order of the file, name of the sections for ini (list(str)) |
| `configRequiredKeys` | oui | name of the keys of the root who must be in the config (list(str)) |
| `configMissingKeys` | non | name of the required keys who are not in the config (list(str)) |
| `configIsComplete` | non | allow to know if the config is valid and contains all the required keys (bool) |

**Méthodes ajoutées par cette classe**

#### `search_config_format` *(statique)*

```python
search_config_format(filePath: str)
```

```text
search the format of the config from the name of the file
```

Renvoie : str ("" if the format is not known)

#### `read_env_keys` *(statique)*

```python
read_env_keys(content: str)
```

```text
read the name of the keys of an env content
(one doubtful line refuse all the content: a piece of a value on several lines must never be taken for a key)
```

Renvoie : list (False if the content is not valid)

#### `read_config_keys` *(statique)*

```python
read_config_keys(filePath: str, configFormat: str)
```

```text
read the name of the keys of the root of a config file (name of the sections for ini)
(the error of the reader is never given: it can contain a piece of the config)
```

Renvoie : list (False if the reading failed or if the format has no reader)

#### `search_config_informations` *(statique)*

```python
search_config_informations(filePath: str)
```

```text
search the informations of the config of a file on the disk
```

Renvoie : dict

**Méthodes de ses mères réécrites par cette classe** : `search_file_informations`, `restore_file_informations`, `update`, `to_dict`, `from_dict`

## EncryptedFile

Fichier : [`classes/utils/files/encryptedFile.py`](../../../classes/utils/files/encryptedFile.py) · Hérite de : `File`

```text
class contained all informations of an encrypted file of the disk, searched with the FileTool and the EncryptedFileTool:
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `encryptedIsAnalyzed` | non | allow to know if the content was decrypted with the good secret key at the last search, see analyze (bool) |
| `encryptedFormat` | non | method of encryption recognized with the first bytes (SEN1: see ENCRYPTION\_MARK), "" if the file is not encrypted by senna (str) |
| `encryptedIsValid` | non | allow to know if the file looks like a complete encrypted file, it does not say if the content can be decrypted (bool) |

**Méthodes ajoutées par cette classe**

#### `search_encrypted_format` *(statique)*

```python
search_encrypted_format(sample: bytes)
```

```text
recognize the method of encryption with the first bytes of a file
```

Renvoie : str ("" if the file is not encrypted by senna)

#### `search_encrypted_informations` *(statique)*

```python
search_encrypted_informations(filePath: str)
```

```text
search the informations known without the secret key, with only the beginning of the file
```

Renvoie : dict

#### `search_content_informations` *(statique)*

```python
search_content_informations(filePath: str, secretKey: str)
```

```text
search the informations known only with the secret key
```

Renvoie : dict

#### `analyze`

```python
analyze(secretKey: str)
```

```text
search again the informations of the file on the disk, with the ones of its content
(if the content is not decrypted, the informations known without the secret key are updated)
```

Renvoie : bool (True if the content was decrypted: good secret key and file not modified by somebody else)

#### `read_content`

```python
read_content(secretKey: str, defaultValue=False)
```

```text
read and decrypt the content of the file, the content is not kept by the class
(an empty content return b"": compare with defaultValue for recognize a failure)
```

Renvoie : bytes (defaultValue if the reading failed)

#### `write_content`

```python
write_content(content: bytes, secretKey: str)
```

```text
encrypt a content and write it to the file, then the informations of the class are searched again
(the previous content is replaced, the file is created if it does not exist, but not its directory)
```

Renvoie : bool (False if the class is locked or if the writing failed)

**Méthodes de ses mères réécrites par cette classe** : `search_file_informations`, `restore_file_informations`, `to_dict`

## JsonFile

Fichier : [`classes/utils/files/jsonFile.py`](../../../classes/utils/files/jsonFile.py) · Hérite de : `File`

```text
class contained all informations of a json file of the disk, searched with the FileTool and the JsonFileTool:
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `jsonIsValid` | non | allow to know if the content of the file is valid json, False if the file is not found (bool) |
| `jsonRootType` | non | json type of the root (object, array, string, number, boolean, null), "" if the json is not valid (str) |
| `jsonKeys` | non | name of the keys of the root in the order of the file, \[\] if the root is not an object (list(str)) |
| `jsonLength` | non | number of elements of the root, -1 if the root is not an object or an array (int) |

**Méthodes ajoutées par cette classe**

#### `search_json_informations` *(statique)*

```python
search_json_informations(filePath: str)
```

```text
search the informations of the json of a file on the disk with the JsonFileTool
```

Renvoie : dict

**Méthodes de ses mères réécrites par cette classe** : `search_file_informations`, `restore_file_informations`, `to_dict`

## LogFile

Fichier : [`classes/utils/files/logFiles/logFile.py`](../../../classes/utils/files/logFiles/logFile.py) · Hérite de : `File`

```text
class contained all informations of a log file of the disk, searched with the FileTool and the LogFileTool:
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `logIsAnalyzed` | non | allow to know if the log was read at the last search (bool) |
| `logIsValid` | non | allow to know if the log was read and has no damaged line (bool) |
| `logEntryCount` | non | number of entries of the log, -1 if the log is not analyzed (int) |
| `logDamagedLineCount` | non | number of lines who are not a conform entry, -1 if the log is not analyzed (int) |
| `logLevelCounts` | non | number of entries of each level (DEBUG, INFO, WARNING, ERROR, CRITICAL), {} if the log is not analyzed (dict) |
| `logFirstDatetime` | non | datetime of the oldest entry, in UTC (datetime or None) |
| `logLastDatetime` | non | datetime of the newest entry, in UTC (datetime or None) |
| `logFirstDatetimeIsoFormat` | non | (str) |
| `logLastDatetimeIsoFormat` | non | (str) |

**Méthodes ajoutées par cette classe**

#### `convert_log_summary` *(statique)*

```python
convert_log_summary(summary: dict)
```

```text
convert the summary of a LogFileTool (False if the log was not read) to the informations of the class
```

Renvoie : dict

#### `search_log_informations` *(statique)*

```python
search_log_informations(filePath: str, withAnalysis: bool = True)
```

```text
search the informations of the log of a file on the disk, line by line
(withAnalysis: False for never read the content of the file)
```

Renvoie : dict

**Méthodes de ses mères réécrites par cette classe** : `search_file_informations`, `restore_file_informations`, `to_dict`

## BytesConfigFile

Fichier : [`classes/utils/files/configFiles/bytesConfigFile.py`](../../../classes/utils/files/configFiles/bytesConfigFile.py) · Hérite de : `BytesFile`, `ConfigFile`

```text
class contained all informations of a bytes config file of the disk, searched with the FileTool and the BytesFileTool:
```

**Méthodes de ses mères réécrites par cette classe** : `search_config_format`, `read_config_keys`, `search_config_informations`, `search_file_informations`, `restore_file_informations`, `to_dict`

## BytesLogFile

Fichier : [`classes/utils/files/logFiles/bytesLogFile.py`](../../../classes/utils/files/logFiles/bytesLogFile.py) · Hérite de : `BytesFile`, `LogFile`

```text
class contained all informations of a bytes log file of the disk, searched with the FileTool, the BytesFileTool and the BytesLogFileTool:
```

**Méthodes de ses mères réécrites par cette classe** : `search_log_informations`, `search_file_informations`, `restore_file_informations`, `to_dict`

## EncryptedConfigFile

Fichier : [`classes/utils/files/configFiles/encryptedConfigFile.py`](../../../classes/utils/files/configFiles/encryptedConfigFile.py) · Hérite de : `EncryptedFile`, `ConfigFile`

```text
class contained all informations of an encrypted config file of the disk, searched with the FileTool and the EncryptedFileTool:
```

**Méthodes ajoutées par cette classe**

#### `convert_content_to_config` *(statique)*

```python
convert_content_to_config(content: bytes)
```

```text
convert a decrypted content to a config: a json object encoded with BYTES_ENCODING
(the error of the reader is never given: it can contain a piece of the config)
```

Renvoie : dict (False if the content is not a config)

#### `convert_config_to_content` *(statique)*

```python
convert_config_to_content(config: dict)
```

```text
convert a config to a content ready to be encrypted: a json object encoded with BYTES_ENCODING
```

Renvoie : bytes (False if the config is not conform)

#### `read_config`

```python
read_config(secretKey: str, defaultValue=False)
```

```text
read and decrypt the config, its values are not kept by the class
(an empty config return {}: compare with defaultValue for recognize a failure)
```

Renvoie : dict (defaultValue if the reading failed)

#### `write_config`

```python
write_config(config: dict, secretKey: str)
```

```text
encrypt a config and write it to the file, then the informations of the class are searched again
(the previous config is replaced, the file is created if it does not exist, but not its directory)
```

Renvoie : bool (False if the class is locked, if the config is not conform or if the writing failed)

**Méthodes de ses mères réécrites par cette classe** : `search_config_format`, `read_config_keys`, `search_config_informations`, `search_content_informations`, `search_file_informations`, `restore_file_informations`, `to_dict`

## EncryptedLogFile

Fichier : [`classes/utils/files/logFiles/encryptedLogFile.py`](../../../classes/utils/files/logFiles/encryptedLogFile.py) · Hérite de : `EncryptedFile`, `LogFile`

```text
class contained all informations of an encrypted log file of the disk, searched with the FileTool, the EncryptedFileTool and the EncryptedLogFileTool:
```

**Méthodes ajoutées par cette classe**

#### `read_log_entries`

```python
read_log_entries(secretKey: str, minimumLevel: str = 'DEBUG', startDatetime: datetime = None, endDatetime: datetime = None, sourceName: str = None, searchedMessage: str = None, maxEntries: int = 0, defaultValue=False)
```

```text
read and decrypt the entries of the log, with the optional filters of the EncryptedLogFileTool, the entries are not kept by the class
(a log without entry return []: compare with defaultValue for recognize a failure)
```

Renvoie : list of dict (defaultValue if the reading failed)

#### `append_log_entry`

```python
append_log_entry(message: str, secretKey: str, level: str = 'INFO', sourceName: str = 'senna core', entryDatetime: datetime = None)
```

```text
append an encrypted entry at the end of the log, dated now if entryDatetime is None
(the informations of the class do not change: read all the log at each entry would be too slow, use analyze for update them)
```

Renvoie : bool (False if the class is locked or if the writing failed)

**Méthodes de ses mères réécrites par cette classe** : `search_encrypted_informations`, `search_log_informations`, `search_content_informations`, `search_file_informations`, `restore_file_informations`, `read_content`, `write_content`, `to_dict`

## JsonConfigFile

Fichier : [`classes/utils/files/configFiles/jsonConfigFile.py`](../../../classes/utils/files/configFiles/jsonConfigFile.py) · Hérite de : `JsonFile`, `ConfigFile`

```text
class contained all informations of a json config file of the disk, searched with the FileTool and the JsonFileTool:
```

**Méthodes de ses mères réécrites par cette classe** : `search_config_format`, `search_config_informations`, `search_file_informations`, `restore_file_informations`, `to_dict`

## JsonLogFile

Fichier : [`classes/utils/files/logFiles/jsonLogFile.py`](../../../classes/utils/files/logFiles/jsonLogFile.py) · Hérite de : `JsonFile`, `LogFile`

```text
class contained all informations of a json log file of the disk, searched with the FileTool and the JsonLogFileTool:
```

**Méthodes ajoutées par cette classe**

#### `convert_log_to_json_informations` *(statique)*

```python
convert_log_to_json_informations(logInformations: dict)
```

```text
get the json informations of the log from its log informations
(a json log contains one json object by line: the complete file is not one json document, so the json informations describe the lines)
```

Renvoie : dict

**Méthodes de ses mères réécrites par cette classe** : `search_json_informations`, `search_log_informations`, `search_file_informations`, `restore_file_informations`, `to_dict`
