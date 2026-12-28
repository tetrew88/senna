# Référence : Outils des fichiers et des dossiers

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`FileTool`](#filetool) · [`FolderTool`](#foldertool) · [`BytesFileTool`](#bytesfiletool) · [`EncryptedFileTool`](#encryptedfiletool) · [`JsonFileTool`](#jsonfiletool) · [`LogFileTool`](#logfiletool) · [`BytesLogFileTool`](#byteslogfiletool) · [`EncryptedLogFileTool`](#encryptedlogfiletool) · [`JsonLogFileTool`](#jsonlogfiletool)

## FileTool

Fichier : [`classes/tools/fileTools/fileTool.py`](../../../classes/tools/fileTools/fileTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functionality of a file tool:
```

**Méthodes ajoutées par cette classe**

#### `file_exists` *(statique)*

```python
file_exists(filePath: str)
```

```text
check if a file exists on disk
```

Renvoie : bool

#### `get_file_path` *(statique)*

```python
get_file_path(filePath: str)
```

```text
get the normalized absolute file path
```

Renvoie : str

#### `get_file_directory` *(statique)*

```python
get_file_directory(filePath: str)
```

```text
get the parent directory absolute path
```

Renvoie : str

#### `get_file_name` *(statique)*

```python
get_file_name(filePath: str, withExtension: bool = True)
```

```text
get the file name with or without extension
```

Renvoie : str

#### `get_file_extension` *(statique)*

```python
get_file_extension(filePath: str)
```

```text
get the file extension
```

Renvoie : str

#### `get_file_size` *(statique)*

```python
get_file_size(filePath: str)
```

```text
get the file size in bytes
```

Renvoie : int

#### `get_file_permissions` *(statique)*

```python
get_file_permissions(filePath: str)
```

```text
get the octal permission string of the file
```

Renvoie : str

#### `get_file_creation_datetime` *(statique)*

```python
get_file_creation_datetime(filePath: str)
```

```text
get the file creation datetime, in UTC
```

Renvoie : datetime

#### `get_file_modification_datetime` *(statique)*

```python
get_file_modification_datetime(filePath: str)
```

```text
get the file last modification datetime, in UTC
```

Renvoie : datetime

#### `get_file_access_datetime` *(statique)*

```python
get_file_access_datetime(filePath: str)
```

```text
get the file last access datetime, in UTC
```

Renvoie : datetime

#### `get_file_checksum` *(statique)*

```python
get_file_checksum(filePath: str)
```

```text
compute the SHA-256 checksum of the file content
```

Renvoie : str

#### `get_file_metadata` *(statique)*

```python
get_file_metadata(filePath: str, includeChecksum: bool = False)
```

```text
get all metadata of the file
```

Renvoie : dict

#### `is_file_readable` *(statique)*

```python
is_file_readable(filePath: str)
```

```text
know if the file is readable
```

Renvoie : bool

#### `is_file_writable` *(statique)*

```python
is_file_writable(filePath: str)
```

```text
know if the file is writable
```

Renvoie : bool

#### `is_file_executable` *(statique)*

```python
is_file_executable(filePath: str)
```

```text
know if the file is executable
```

Renvoie : bool

#### `is_file_symlink` *(statique)*

```python
is_file_symlink(filePath: str)
```

```text
know if the file is a symbolic link
```

Renvoie : bool

#### `is_case_rename` *(statique)*

```python
is_case_rename(sourcePath: str, destinationPath: str)
```

```text
know if the destination is the same file with only the case of the name changed
(on Windows and macOS "a.txt" and "A.txt" are the same file)
```

Renvoie : bool

#### `read_file` *(statique)*

```python
read_file(filePath: str, encoding: str = 'utf-8')
```

```text
read text content from the file
```

Renvoie : str

#### `write_file` *(statique)*

```python
write_file(filePath: str, content: str, encoding: str = 'utf-8', overwrite: bool = True)
```

```text
write text content to the file
```

Renvoie : bool

#### `append_file` *(statique)*

```python
append_file(filePath: str, content: str, encoding: str = 'utf-8')
```

```text
append text content to the file
```

Renvoie : bool

#### `rename_file` *(statique)*

```python
rename_file(filePath: str, newName: str, overwrite: bool = False)
```

```text
rename the file in its parent directory
```

Renvoie : bool

#### `copy_file` *(statique)*

```python
copy_file(sourcePath: str, destinationPath: str, overwrite: bool = False)
```

```text
copy the file to a destination path
```

Renvoie : bool

#### `move_file` *(statique)*

```python
move_file(sourcePath: str, destinationPath: str, overwrite: bool = False)
```

```text
move the file to a destination path
```

Renvoie : bool

#### `delete_file` *(statique)*

```python
delete_file(filePath: str)
```

```text
delete the file from disk
```

Renvoie : bool

## FolderTool

Fichier : [`classes/tools/folderTools/folderTool.py`](../../../classes/tools/folderTools/folderTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functionality of a folder tool:
```

**Méthodes ajoutées par cette classe**

#### `folder_exists` *(statique)*

```python
folder_exists(folderPath: str)
```

```text
check if a folder exists on disk
```

Renvoie : bool

#### `path_exists` *(statique)*

```python
path_exists(path: str)
```

```text
check if something (folder, file or link, even a broken link) already uses a path
(a path which can not be checked is considered as used: nothing is ever written on it)
```

Renvoie : bool

#### `normalize_path` *(statique)*

```python
normalize_path(folderPath: str)
```

```text
get the absolute path of a folder without follow the link
(get_folder_path give the path of the target of the link)
```

Renvoie : str

#### `get_folder_path` *(statique)*

```python
get_folder_path(folderPath: str)
```

```text
get the real absolute folder path, the target of the link if the folder is a link
```

Renvoie : str

#### `get_folder_parent_directory` *(statique)*

```python
get_folder_parent_directory(folderPath: str)
```

```text
get the parent directory absolute path
```

Renvoie : str

#### `get_folder_name` *(statique)*

```python
get_folder_name(folderPath: str)
```

```text
get the folder name, "" for the root of a disk
```

Renvoie : str

#### `get_folder_permissions` *(statique)*

```python
get_folder_permissions(folderPath: str)
```

```text
get the octal permission string of the folder
```

Renvoie : str

#### `get_folder_creation_datetime` *(statique)*

```python
get_folder_creation_datetime(folderPath: str)
```

```text
get the folder creation datetime, in UTC
```

Renvoie : datetime

#### `get_folder_modification_datetime` *(statique)*

```python
get_folder_modification_datetime(folderPath: str)
```

```text
get the folder last modification datetime, in UTC
```

Renvoie : datetime

#### `get_folder_access_datetime` *(statique)*

```python
get_folder_access_datetime(folderPath: str)
```

```text
get the folder last access datetime, in UTC
```

Renvoie : datetime

#### `get_folder_metadata` *(statique)*

```python
get_folder_metadata(folderPath: str, includeContent: bool = False)
```

```text
get all metadata of the folder
(includeContent read all the subfolders: it can be long on a big folder)
```

Renvoie : dict

#### `is_folder_readable` *(statique)*

```python
is_folder_readable(folderPath: str)
```

```text
know if the content of the folder can be listed (the folder is really opened: works on all systems)
```

Renvoie : bool

#### `is_folder_writable` *(statique)*

```python
is_folder_writable(folderPath: str)
```

```text
know if the folder is writable (on Windows: the specific rights of the user are not checked)
```

Renvoie : bool

#### `is_folder_traversable` *(statique)*

```python
is_folder_traversable(folderPath: str)
```

```text
know if the elements of the folder can be reached (on Windows: the specific rights of the user are not checked)
```

Renvoie : bool

#### `is_folder_empty` *(statique)*

```python
is_folder_empty(folderPath: str)
```

```text
know if the folder contains nothing (False if the folder can not be read)
```

Renvoie : bool

#### `is_folder_symlink` *(statique)*

```python
is_folder_symlink(folderPath: str)
```

```text
know if the path is a symbolic link
```

Renvoie : bool

#### `is_folder_junction` *(statique)*

```python
is_folder_junction(folderPath: str)
```

```text
know if the path is a Windows junction (always False on the other systems)
```

Renvoie : bool

#### `is_folder_link` *(statique)*

```python
is_folder_link(folderPath: str)
```

```text
know if the path is a link: symbolic link or Windows junction
```

Renvoie : bool

#### `is_same_folder` *(statique)*

```python
is_same_folder(firstPath: str, secondPath: str)
```

```text
know if two paths are the same folder of the disk, the links are followed
```

Renvoie : bool

#### `is_path_inside_folder` *(statique)*

```python
is_path_inside_folder(path: str, folderPath: str)
```

```text
know if a path is inside a folder, at any level (the path does not need to exist)
```

Renvoie : bool

#### `is_folder_root` *(statique)*

```python
is_folder_root(folderPath: str)
```

```text
know if the folder is the root of a disk or the place where a disk is mounted
```

Renvoie : bool

#### `is_folder_protected` *(statique)*

```python
is_folder_protected(folderPath: str)
```

```text
know if the folder must never be renamed, moved or deleted
(root of a disk, user directory, or folder which contains the user directory)
(if the user directory can not be found, all the folders are protected)
```

Renvoie : bool

#### `is_case_rename` *(statique)*

```python
is_case_rename(sourcePath: str, destinationPath: str)
```

```text
know if the destination is the same folder with only the case of the name changed
(on Windows and macOS "archive" and "Archive" are the same folder)
```

Renvoie : bool

#### `read_folder_entries` *(statique)*

```python
read_folder_entries(folderPath: str)
```

```text
read the direct elements of a folder, separated in files and subfolders
(a link is never followed: a link to a folder is given in the subfolders)
```

Renvoie : dict (False if the folder can not be read)

#### `explore_folder` *(statique)*

```python
explore_folder(folderPath: str)
```

```text
read all the elements of a folder and of its subfolders
(the links are listed but never opened: a link to a parent folder can not create an infinite loop)
(isComplete is False if a subfolder can not be read)
```

Renvoie : dict (False if the folder can not be read)

#### `get_folder_files` *(statique)*

```python
get_folder_files(folderPath: str, recursive: bool = False)
```

```text
get the sorted paths of the files of the folder
(recursive read also all the subfolders, those which can not be read are ignored)
```

Renvoie : list (False if the folder can not be read)

#### `get_folder_subfolders` *(statique)*

```python
get_folder_subfolders(folderPath: str, recursive: bool = False)
```

```text
get the sorted paths of the subfolders of the folder
(recursive read also all the subfolders, those which can not be read are listed but not opened)
```

Renvoie : list (False if the folder can not be read)

#### `analyze_folder` *(statique)*

```python
analyze_folder(folderPath: str)
```

```text
compute the size and count the files and the subfolders of the folder, at all the levels
(it can be long on a big folder; the target of a link is never counted)
(contentIsComplete is False if an element can not be read: the values are then a minimum)
```

Renvoie : dict (size, fileCount, subfolderCount: -1 if the folder can not be read)

#### `get_folder_size` *(statique)*

```python
get_folder_size(folderPath: str)
```

```text
get the size in bytes of all the files of the folder, at all the levels (it can be long on a big folder)
```

Renvoie : int

#### `get_folder_file_count` *(statique)*

```python
get_folder_file_count(folderPath: str)
```

```text
get the number of files of the folder, at all the levels (it can be long on a big folder)
```

Renvoie : int

#### `get_folder_subfolder_count` *(statique)*

```python
get_folder_subfolder_count(folderPath: str)
```

```text
get the number of subfolders of the folder, at all the levels (it can be long on a big folder)
```

Renvoie : int

#### `create_folder` *(statique)*

```python
create_folder(folderPath: str, createParents: bool = False)
```

```text
create an empty folder, refused if the path is already used
(createParents create also the missing parent folders)
```

Renvoie : bool

#### `rename_folder` *(statique)*

```python
rename_folder(folderPath: str, newName: str)
```

```text
rename the folder in its parent directory, refused if the new name is already used
(if the folder is a link, the link is renamed, not its target)
```

Renvoie : bool

#### `copy_folder` *(statique)*

```python
copy_folder(sourcePath: str, destinationPath: str)
```

```text
copy the folder and all its content to a destination path
(refused if the destination is already used, if it is inside the folder, or if the folder contains a Windows junction)
(the symbolic links are copied as links; a failed copy leaves nothing at the destination)
```

Renvoie : bool

#### `move_folder` *(statique)*

```python
move_folder(sourcePath: str, destinationPath: str)
```

```text
move the folder and all its content to a destination path
(refused if the destination is already used or if it is inside the folder)
(to an other disk: the folder is copied, then deleted only if the copy is complete;
if this deletion fails the method return False, but the complete copy stays at the destination)
```

Renvoie : bool

#### `delete_folder` *(statique)*

```python
delete_folder(folderPath: str, deleteContent: bool = False)
```

```text
delete the folder from disk
(a folder which is not empty is refused, except if deleteContent is True: all its content is then lost)
(a protected folder, or a folder which contains a mounted disk, is always refused)
(if the folder is a link, only the link is deleted; the links of the content are deleted but never followed)
(if an element can not be deleted the method return False, but the elements already deleted are lost)
```

Renvoie : bool

#### `contains_junction` *(statique)*

```python
contains_junction(folderPath: str)
```

```text
know if a subfolder is a Windows junction, at any level
(the copy would open the junction and could never end)
```

Renvoie : bool

#### `contains_mounted_disk` *(statique)*

```python
contains_mounted_disk(folderPath: str)
```

```text
know if a disk is mounted in a subfolder, at any level
(the deletion of the folder would erase the content of this disk)
```

Renvoie : bool

#### `retry_read_only_deletion` *(statique)*

```python
retry_read_only_deletion(deleteFunction, path: str, error: Exception)
```

```text
method used by delete_folder for retry the deletion of an element refused by Windows because it is read-only
(Linux and macOS already delete these elements; all the other failures are raised again and stop the deletion)
```

Renvoie : None

## BytesFileTool

Fichier : [`classes/tools/fileTools/bytesFileTool.py`](../../../classes/tools/fileTools/bytesFileTool.py) · Hérite de : `FileTool`

```text
class contained all basic information/functionality of a bytes file tool:
```

**Méthodes ajoutées par cette classe**

#### `read_bytes_file` *(statique)*

```python
read_bytes_file(filePath: str, defaultValue=False)
```

```text
read the raw content of the file, without conversion of the encoding or the line endings
(an empty file return b"": compare with defaultValue for recognize a failure)
```

Renvoie : bytes (defaultValue if the reading failed)

#### `write_bytes_file` *(statique)*

```python
write_bytes_file(filePath: str, content: bytes, overwrite: bool = True)
```

```text
write raw content to the file, without conversion of the encoding or the line endings
```

Renvoie : bool

#### `append_bytes_file` *(statique)*

```python
append_bytes_file(filePath: str, content: bytes)
```

```text
append raw content at the end of the file, without conversion of the encoding or the line endings
```

Renvoie : bool

## EncryptedFileTool

Fichier : [`classes/tools/fileTools/encryptedFileTool.py`](../../../classes/tools/fileTools/encryptedFileTool.py) · Hérite de : `FileTool`

```text
class contained all basic information/functionality of an encrypted file tool:
```

**Méthodes ajoutées par cette classe**

#### `is_encrypted_file` *(statique)*

```python
is_encrypted_file(filePath: str)
```

```text
know if a file looks like a file encrypted by senna: good first bytes and sufficient size
(only the beginning of the file is read, it does not say if the content can be decrypted: read_encrypted_file does it)
```

Renvoie : bool

#### `read_encrypted_file` *(statique)*

```python
read_encrypted_file(filePath: str, secretKey: str, defaultValue=False)
```

```text
read and decrypt the content of the file
(the reading fails if the file is not encrypted, if it was encrypted with another secret key, or if something was changed in the file)
(an empty content return b"": compare with defaultValue for recognize a failure)
```

Renvoie : bytes (defaultValue if the reading failed)

#### `write_encrypted_file` *(statique)*

```python
write_encrypted_file(filePath: str, content: bytes, secretKey: str, overwrite: bool = True)
```

```text
encrypt a content and write it to the file: the content is never written in clear on the disk
(a failure never damages the existing file)
```

Renvoie : bool

## JsonFileTool

Fichier : [`classes/tools/fileTools/jsonFileTool.py`](../../../classes/tools/fileTools/jsonFileTool.py) · Hérite de : `FileTool`

```text
class contained all basic information/functionality of a json file tool:
```

**Méthodes ajoutées par cette classe**

#### `is_json_file` *(statique)*

```python
is_json_file(filePath: str, encoding: str = 'utf-8')
```

```text
know if the content of the file is valid json
```

Renvoie : bool

#### `refuse_json_constant` *(statique)*

```python
refuse_json_constant(constant: str)
```

```text
refuse the constants who are not standard json (NaN, Infinity, -Infinity)
```

#### `read_json_file` *(statique)*

```python
read_json_file(filePath: str, encoding: str = 'utf-8', defaultValue=False)
```

```text
read the json data of the file
(false, null, {} and [] are valid json: use defaultValue or is_json_file for recognize a failure)
```

Renvoie : json data (defaultValue if the reading failed)

#### `write_json_file` *(statique)*

```python
write_json_file(filePath: str, data, encoding: str = 'utf-8', overwrite: bool = True, indent: int = 4)
```

```text
write data in json to the file
```

Renvoie : bool

#### `update_json_file` *(statique)*

```python
update_json_file(filePath: str, updateData: dict, encoding: str = 'utf-8', indent: int = 4)
```

```text
merge data into the json dict of the file, nested dict included
```

Renvoie : bool

## LogFileTool

Fichier : [`classes/tools/fileTools/logFileTools/logFileTool.py`](../../../classes/tools/fileTools/logFileTools/logFileTool.py) · Hérite de : `FileTool`

```text
class contained all basic information/functionality of a log file tool:
```

**Méthodes ajoutées par cette classe**

#### `normalize_log_datetime` *(statique)*

```python
normalize_log_datetime(value: datetime)
```

```text
get a datetime in UTC, with its timezone, like all the datetime of the core
(a datetime without timezone is in the local time of the computer: it is the case of the lines written by the old versions of the core)
(python can't compare a datetime with a timezone and a datetime without timezone)
```

Renvoie : datetime (None if the value is not usable)

#### `escape_log_text` *(statique)*

```python
escape_log_text(text: str)
```

```text
write a text on only one line, without tabulation:
a new line in a message never creates a false entry, and a tabulation never creates a false column
```

Renvoie : str

#### `unescape_log_text` *(statique)*

```python
unescape_log_text(escapedText: str)
```

```text
find the original text of a text escaped by escape_log_text
```

Renvoie : str

#### `create_log_entry` *(statique)*

```python
create_log_entry(message: str, level: str = 'INFO', sourceName: str = 'senna core', entryDatetime: datetime = None)
```

```text
create a conform log entry, dated now if entryDatetime is None
```

Renvoie : dict (datetime, level, sourceName, message) (False if a value is not conform)

#### `convert_log_entry_to_line` *(statique)*

```python
convert_log_entry_to_line(entry: dict)
```

```text
convert a log entry to a line of the file: datetime, level, sourceName and message, separated by a tabulation
```

Renvoie : bytes (False if the entry is not conform)

#### `convert_line_to_log_entry` *(statique)*

```python
convert_line_to_log_entry(line: bytes)
```

```text
convert a line of the file to a log entry
```

Renvoie : dict (False if the line is damaged)

#### `clean_log_line` *(statique)*

```python
clean_log_line(line: bytes)
```

```text
remove the end of a line, and the BOM that some Windows editors add at the beginning of the file
```

Renvoie : bytes

#### `is_log_entry_wanted` *(statique)*

```python
is_log_entry_wanted(entry: dict, minimumLevel: str = 'DEBUG', startDatetime: datetime = None, endDatetime: datetime = None, sourceName: str = None, searchedMessage=None)
```

```text
know if a log entry respects all the filters (a filter with the value None is not used)
```

Renvoie : bool

#### `search_log_entries` *(statique)*

```python
search_log_entries(filePath: str, lineConverter, minimumLevel: str = 'DEBUG', startDatetime: datetime = None, endDatetime: datetime = None, sourceName: str = None, searchedMessage=None, maxEntries: int = 0, defaultValue=False)
```

```text
read the entries of a log line by line, with the converter of its format (lineConverter: the method convert_line_to_log_entry of the tool)
(a damaged line is ignored and never prevents the reading of the others, only the wanted entries are kept in memory)
```

Renvoie : list of dict, in the order of the file (defaultValue if the reading failed or if a filter is not conform)

#### `summarize_log_file` *(statique)*

```python
summarize_log_file(filePath: str, lineConverter)
```

```text
count the entries of a log line by line, with the converter of its format (lineConverter: the method convert_line_to_log_entry of the tool)
(no entry is kept in memory, an empty line is not an entry and not a damaged line)
```

Renvoie : dict (entryCount, damagedLineCount, levelCounts, firstDatetime, lastDatetime) (False if the reading failed)

#### `read_log_entries` *(statique)*

```python
read_log_entries(filePath: str, minimumLevel: str = 'DEBUG', startDatetime: datetime = None, endDatetime: datetime = None, sourceName: str = None, searchedMessage: str = None, maxEntries: int = 0, defaultValue=False)
```

```text
read the entries of the log, with optional filters
(startDatetime and endDatetime are included, maxEntries keeps only the last entries, 0: all the entries)
(a log without entry return []: compare with defaultValue for recognize a failure)
```

Renvoie : list of dict (defaultValue if the reading failed)

#### `read_log_summary` *(statique)*

```python
read_log_summary(filePath: str)
```

```text
know the number of entries, of damaged lines, the levels and the dates of the log, never the messages
```

Renvoie : dict (entryCount, damagedLineCount, levelCounts, firstDatetime, lastDatetime) (False if the reading failed)

#### `append_log_line` *(statique)*

```python
append_log_line(filePath: str, line: bytes)
```

```text
append one line at the end of the log, the rest of the file is never read or written again
(the file is created if it does not exist, but not its directory)
```

Renvoie : bool

#### `append_log_entry` *(statique)*

```python
append_log_entry(filePath: str, message: str, level: str = 'INFO', sourceName: str = 'senna core', entryDatetime: datetime = None)
```

```text
append an entry at the end of the log, dated now if entryDatetime is None
(the file is created if it does not exist, but not its directory)
```

Renvoie : bool

#### `is_log_rotation_needed` *(statique)*

```python
is_log_rotation_needed(filePath: str, maxSize: int)
```

```text
know if the log reached its maximum size in bytes
```

Renvoie : bool

#### `get_log_archive_path` *(statique)*

```python
get_log_archive_path(filePath: str, archiveNumber: int)
```

```text
get the path of an archive of the log: app.log gives app.1.log, app.2.log...
(the number is before the extension: the archive opens with the same program as the log)
```

Renvoie : str ("" if a value is not conform)

#### `get_log_archives` *(statique)*

```python
get_log_archives(filePath: str)
```

```text
get the path of the existing archives of the log, from the newest (number 1) to the oldest
```

Renvoie : list of str

#### `rotate_log_file` *(statique)*

```python
rotate_log_file(filePath: str, maxArchives: int = 5)
```

```text
transform the log into an archive: app.log becomes app.1.log, app.1.log becomes app.2.log...
(the oldest archive is deleted only when maxArchives is reached, the next entry creates a new log)
```

Renvoie : bool

## BytesLogFileTool

Fichier : [`classes/tools/fileTools/logFileTools/bytesLogFileTool.py`](../../../classes/tools/fileTools/logFileTools/bytesLogFileTool.py) · Hérite de : `BytesFileTool`, `LogFileTool`

```text
class contained all basic information/functionality of a bytes log file tool:
```

**Méthodes ajoutées par cette classe**

#### `escape_log_bytes` *(statique)*

```python
escape_log_bytes(content: bytes)
```

```text
write raw content on only one line, without tabulation:
the same rules as escape_log_text, but on bytes
```

Renvoie : bytes

#### `unescape_log_bytes` *(statique)*

```python
unescape_log_bytes(escapedContent: bytes)
```

```text
find the original content of a content escaped by escape_log_bytes
```

Renvoie : bytes

**Méthodes de ses mères réécrites par cette classe** : `create_log_entry`, `convert_log_entry_to_line`, `convert_line_to_log_entry`, `read_log_entries`, `read_log_summary`, `append_log_entry`

## EncryptedLogFileTool

Fichier : [`classes/tools/fileTools/logFileTools/encryptedLogFileTool.py`](../../../classes/tools/fileTools/logFileTools/encryptedLogFileTool.py) · Hérite de : `EncryptedFileTool`, `LogFileTool`

```text
class contained all basic information/functionality of an encrypted log file tool:
```

**Méthodes de ses mères réécrites par cette classe** : `convert_log_entry_to_line`, `convert_line_to_log_entry`, `read_log_entries`, `read_log_summary`, `append_log_entry`

## JsonLogFileTool

Fichier : [`classes/tools/fileTools/logFileTools/jsonLogFileTool.py`](../../../classes/tools/fileTools/logFileTools/jsonLogFileTool.py) · Hérite de : `JsonFileTool`, `LogFileTool`

```text
class contained all basic information/functionality of a json log file tool:
```

**Méthodes de ses mères réécrites par cette classe** : `create_log_entry`, `convert_log_entry_to_line`, `convert_line_to_log_entry`, `read_log_entries`, `read_log_summary`, `append_log_entry`
