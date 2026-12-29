# Référence : Sécurité et chiffrement

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`SecretKey`](#secretkey) · [`EncryptionTool`](#encryptiontool) · [`SecretKeyFile`](#secretkeyfile) · [`SecretKeyTool`](#secretkeytool)

## SecretKey

Fichier : [`classes/utils/secretKeys/secretKey.py`](../../../classes/utils/secretKeys/secretKey.py) · Hérite de : `MainClass`

```text
class which keeps in memory the secret key shared by the programs, and describes it without show it

    the value of the key is only given by secretKeyValue:
        it is never in to_dict, to_json, to_bytes, in the text of the class, in an event or in an error
        so a class saved then loaded again knows its fingerprint, but not its value: secretKeyIsLoaded is False

    difference with SecretKeyFile and SecretKeyTool:
        SecretKey: the key itself, in the memory of the program
        SecretKeyFile: the file of the disk which contains the key
        SecretKeyTool: the actions (create, read, save, protect...), it keeps nothing

    example:
        secretKey = SecretKeyFile(filePath=SecretKeyTool.get_secret_key_file_path()).read_secret_key()

        if secretKey is not False:
            server.start(secretKey.secretKeyValue)
            print(secretKey.secretKeyFingerprint)
```

**Paramètres de création ajoutés par cette classe**

- `secretKeyValue: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `secretKeyValue` | oui | value of the key, "" if it is not known by this instance, never write it in a log or in an event (str) |
| `secretKeyFingerprint` | non | short code which allows to recognize the key without show it, "" if the key is not conform (str) |
| `secretKeyIsValid` | non | allow to know if the value can be used for encrypt and sign: 32 characters or more (bool) |
| `secretKeyIsLoaded` | non | allow to know if the value is known by this instance, it is not in to\_dict (bool) |

**Méthodes ajoutées par cette classe**

#### `set_secret_key_value`

```python
set_secret_key_value(value: str)
```

```text
set the value of the key, and the informations which come from it
(used by the class: from outside, use secretKeyValue, which respects readOnly)
```

#### `create_secret_key`

```python
create_secret_key()
```

```text
replace the value by a new secret key, it is only in memory: see write_secret_key of SecretKeyFile
(the data encrypted with the old key can not be read with the new one)
```

Renvoie : bool (False if the class is locked)

#### `is_same_secret_key`

```python
is_same_secret_key(other)
```

```text
know if two instances describe the same key, with their fingerprints
(the values are not needed: a program can compare its key with the one of another computer, received without its value)

    example:
        secretKey.is_same_secret_key(SecretKey.__init_from_dict__(receivedData))
```

Renvoie : bool (False if one of the keys is not valid)

**Méthodes de ses mères réécrites par cette classe** : `get_restored_attributes_names`, `restore_informations`, `update`, `to_dict`, `from_dict`, `clone`

## EncryptionTool

Fichier : [`classes/tools/encryptionTools/encryptionTool.py`](../../../classes/tools/encryptionTools/encryptionTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functionality of a encryption tool:
```

**Méthodes ajoutées par cette classe**

#### `create_encryption_key` *(statique)*

```python
create_encryption_key(secretKey: str)
```

```text
create the key which encrypts, from the secret key: the same secret key always gives the same key
(the secret key also signs the messages: a key must have only one use, so another one is created for the encryption)
```

Renvoie : bytes (b"" if the secret key is not conform)

#### `encrypt_data` *(statique)*

```python
encrypt_data(data: bytes, secretKey: str)
```

```text
hide a data: only somebody who knows the secret key can read it
    - the result contains: the mark of senna, a random number, the hidden data, and a proof that nothing was changed
    - the same data encrypted two times gives two different results: somebody who listens can not compare them
    - the size of the data is not hidden

    example:
        EncryptionTool.encrypt_data(b"light on", secretKey) -> b"SEN1..."
```

Renvoie : bytes (b"" if the data is not encrypted: value not conform)

#### `decrypt_data` *(statique)*

```python
decrypt_data(encryptedData: bytes, secretKey: str)
```

```text
find again a data hidden by encrypt_data
(a data is refused if it is not encrypted, if it was encrypted with another secret key, or if something was changed)
```

Renvoie : bytes (None if the data is refused)

## SecretKeyFile

Fichier : [`classes/utils/files/secretKeyFile.py`](../../../classes/utils/files/secretKeyFile.py) · Hérite de : `File`

```text
class contained all informations of the file which contains a secret key, searched with the FileTool and the SecretKeyTool:

    (the secret key is never kept by the class: read_secret_key gives it in a SecretKey)

    example, start of a program:
        secretKeyFile = SecretKeyFile(filePath=SecretKeyTool.get_secret_key_file_path(), readOnly=False)

        if secretKeyFile.fileExists == False:
            secretKeyFile.create_secret_key()

        if secretKeyFile.secretKeyFileIsProtected == False:
            secretKeyFile.protect()

        secretKey = secretKeyFile.read_secret_key()
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `secretKeyIsValid` | non | allow to know if the file contains a conform secret key (bool) |
| `secretKeyFingerprint` | non | short code which allows to recognize the secret key without show it, "" if there is no conform secret key (str) |
| `secretKeyFileIsProtected` | non | allow to know if only the user (and the administrators of the computer) can read the file (bool) |

**Méthodes ajoutées par cette classe**

#### `search_secret_key_informations` *(statique)*

```python
search_secret_key_informations(filePath: str)
```

```text
search the informations of the secret key of a file: the secret key is read, then forgotten
```

Renvoie : dict

#### `read_secret_key`

```python
read_secret_key()
```

```text
read the secret key of the file, the secret key is not kept by the class
```

Renvoie : SecretKey (False if the file is not found, or if it does not contain a conform secret key)

#### `write_secret_key`

```python
write_secret_key(secretKey: SecretKey, overwrite: bool = False)
```

```text
write a secret key in the file, then the informations of the class are searched again
(overwrite: True for replace an existing file, without the old secret key the files encrypted with it can not be read anymore)
```

Renvoie : bool (False if the class is locked, if the file exists and overwrite is False, or if the writing failed)

#### `create_secret_key`

```python
create_secret_key(overwrite: bool = False)
```

```text
write a new secret key in the file: to do on only one computer, then the file is copied on the others
(overwrite: True for replace an existing file, without the old secret key the files encrypted with it can not be read anymore)
```

Renvoie : bool (False if the class is locked, if the file exists and overwrite is False, or if the writing failed)

#### `protect`

```python
protect()
```

```text
forbid the file to the other users, then the informations of the class are searched again
```

Renvoie : bool (True if the file is protected)

**Méthodes de ses mères réécrites par cette classe** : `search_file_informations`, `restore_file_informations`, `to_dict`

## SecretKeyTool

Fichier : [`classes/tools/secretKeyTools/secretKeyTool.py`](../../../classes/tools/secretKeyTools/secretKeyTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functionality of a secret key tool:
```

**Méthodes ajoutées par cette classe**

#### `is_secret_key_file_protected` *(statique)*

```python
is_secret_key_file_protected(filePath: str = None)
```

```text
check if only the user can read a secret key file
(the administrators of the computer can always read all the files)
```

Renvoie : bool (False if the file is not found)

#### `create_secret_key` *(statique)*

```python
create_secret_key()
```

```text
create a new secret key, it is not saved: see save_secret_key
```

Renvoie : str (64 characters)

#### `get_secret_key_fingerprint` *(statique)*

```python
get_secret_key_fingerprint(secretKey: str)
```

```text
get a short code which allows to recognize a secret key without show it
    - the same secret key always gives the same fingerprint: two computers with the same one have the same secret key
    - the secret key can not be found again from its fingerprint

    example:
        SecretKeyTool.get_secret_key_fingerprint(secretKey) -> "3F2A-91BC-04D7-E85C"
```

Renvoie : str ("" if the secret key is not conform)

#### `get_secret_key_directory` *(statique)*

```python
get_secret_key_directory()
```

```text
get the folder of the secret key: ".senna", in the home folder of the user
(the same for all the programs of the user, and never in the folder of the code: the secret key can not be sent on GitHub)

    examples:
        Windows: C:\Users\name\.senna
        Raspberry Pi: /home/name/.senna
```

Renvoie : str ("" if the home folder is unknown)

#### `get_secret_key_file_path` *(statique)*

```python
get_secret_key_file_path()
```

```text
get the path of the secret key file, the same for all the programs of the user
```

Renvoie : str ("" if the home folder is unknown)

#### `clean_secret_key` *(statique)*

```python
clean_secret_key(text: str)
```

```text
remove what a text editor can add around a secret key: spaces, ends of line, invisible mark of Windows
```

Renvoie : str

#### `read_secret_key` *(statique)*

```python
read_secret_key(filePath: str = None)
```

```text
read the secret key of a file
(the reading works even if the file is not protected: see is_secret_key_file_protected)
```

Renvoie : str ("" if the file is not found, or if it does not contain a conform secret key)

#### `save_secret_key` *(statique)*

```python
save_secret_key(secretKey: str, filePath: str = None, overwrite: bool = False)
```

```text
save a secret key in a file that the other users can not read
    - an existing file is only replaced if overwrite is True: without the old secret key, the files encrypted with it can not be read anymore
    - if two programs save a key at the same time, only the first one succeeds: read the file after a failure
    - if the disk can not protect the file (some usb keys), nothing is saved

(the folder of the file is created if it does not exist, but not the folders above it)
```

Renvoie : bool

#### `create_secret_key_directory` *(statique)*

```python
create_secret_key_directory(directory: str = None)
```

```text
create the folder of the secret key, forbidden to the other users
(the permissions of an existing folder are not changed)
```

Renvoie : bool (True if the folder exists)

#### `put_file_in_place` *(statique)*

```python
put_file_in_place(temporaryPath: str, filePath: str, overwrite: bool = False)
```

```text
give its final name to a file already written, in only one step: a file cut in the middle is never visible
```

Renvoie : bool (False if the final file exists and overwrite is False)

#### `protect_secret_key_file` *(statique)*

```python
protect_secret_key_file(filePath: str = None)
```

```text
forbid a secret key file to the other users (example: after a copy from another computer)
```

Renvoie : bool (True if the file is protected)

#### `load_windows_libraries` *(statique)*

```python
load_windows_libraries()
```

```text
load the security functions of Windows
(python does not contain them: ctypes allows to call the functions written by Microsoft)
```

Renvoie : tuple (advapi32: functions of the permissions, kernel32: functions of the programs and of the memory)

#### `get_windows_user` *(statique)*

```python
get_windows_user()
```

```text
get the identifier of the current user: "S-1-5-21-..."
(the name of the user is not used: it can be changed, and it can exist two times on a network)
```

Renvoie : str ("" if it is unknown)

#### `get_windows_permissions` *(statique)*

```python
get_windows_permissions(filePath: str)
```

```text
read who can use a file, in the text format of Windows

    example:
        "O:S-1-5-21-...D:P(A;;FA;;;SY)(A;;FA;;;S-1-5-21-...)"
            O: owner of the file
            D: list of the permissions, one between each parentheses: (A: allowed; ; FA: all the actions; ; ; account)
```

Renvoie : str ("" if they are unknown)

#### `set_windows_permissions` *(statique)*

```python
set_windows_permissions(filePath: str, user: str)
```

```text
allow a file only to a user, to the system and to the administrators
(user: identifier given by get_windows_user)
```

Renvoie : bool

#### `check_windows_permissions` *(statique)*

```python
check_windows_permissions(permissions: str, user: str)
```

```text
check that a text of permissions only allows the user, the system and the administrators
(permissions: text given by get_windows_permissions, user: identifier given by get_windows_user)
```

Renvoie : bool (False if something is not understood: the file is then considered as not protected)
