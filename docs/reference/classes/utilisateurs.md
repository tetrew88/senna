# Référence : Utilisateurs et mots de passe

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`User`](#user) · [`UserConsole`](#userconsole) · [`UserIdentifier`](#useridentifier) · [`UserRight`](#userright) · [`UserServer`](#userserver) · [`UserSession`](#usersession) · [`UserStorage`](#userstorage) · [`EncryptedUserStorage`](#encrypteduserstorage) · [`Invited`](#invited) · [`PasswordTool`](#passwordtool) · [`SuperUser`](#superuser) · [`UserClient`](#userclient) · [`UserManager`](#usermanager) · [`UserRightManager`](#userrightmanager) · [`UserTool`](#usertool) · [`Admin`](#admin)

## User

Fichier : [`classes/users/user.py`](../../../classes/users/user.py) · Hérite de : `MainClass`

```text
class which describes the account of a user, without its password

    the same account is used by all the programs of the project

    the password is never known: only its fingerprint is (see PasswordTool)
        it is never in to_dict, to_json, to_bytes, in the text of the class, in an event or in an error
        only get_saved_data gives it, for the class which saves the accounts (see UserStorage)

    the category of a user is its class, it has all the rights of its mothers:
        User: rights common to all the users: looks at the home page and uses the widgets
            Invited(User): guest
            SuperUser(User): person who lives in the house: starts and stops the applications, chooses the widgets
                Admin(SuperUser): adds applications and mods, manages the accounts

    what a category can do by default is in USER_RIGHTS of globalValues, and an administrator can change a right for one person:
        userAllowedRights and userRefusedRights only keep these changes, UserRightManager gives the answer (see its check_right)

    a mod can add its own category: a daughter of one of these classes, registered in the ClassRegistry

    an account can be linked to a person with userPersonUuid: its age, its family and its preferences are there, see Person
        userAge is calculated by UserManager with this person: it is never saved with the account

    an account with isActive False can not login
```

**Paramètres de création ajoutés par cette classe**

- `userName: str = ''`
- `userPasswordHash: str = ''`
- `userPinHash: str = ''`
- `userAllowedRights: list = None`
- `userRefusedRights: list = None`
- `userPersonUuid: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `userName` | oui | name of the account, "" if it is not chosen (str) |
| `userPasswordHash` | oui | fingerprint of the password, "" if it is not known by this instance (str) |
| `userPinHash` | oui | fingerprint of the PIN code, "" if it is not known by this instance (str) |
| `userAllowedRights` | oui | names of the rights given to this person, which its category does not have (list(str)) |
| `userRefusedRights` | oui | names of the rights taken from this person, which its category has (list(str)) |
| `userPersonUuid` | oui | uuid of the person who uses this account, "" if it is not linked (str) |
| `userAge` | non | age of this person, -1 if it is not known by this instance (int) |
| `userCategory` | non | category of the user: name of its class (str) |
| `userCategories` | non | category of the user, then its mothers: the user has the rights of all of them (list(str)) |
| `userHasPassword` | non | allow to know if the fingerprint of the password is known by this instance (bool) |
| `userHasPin` | non | allow to know if the fingerprint of the PIN code is known by this instance (bool) |

**Méthodes ajoutées par cette classe**

#### `has_category`

```python
has_category(category: str)
```

```text
know if the user has the rights of a category

    example:
        user.has_category("SuperUser")   # True for a SuperUser and for an Admin
```

Renvoie : bool (False if the account is disabled)

#### `set_right`

```python
set_right(rightName: str, state: str)
```

```text
change a right for this person, or give back the one of its category
(state: USER_RIGHT_ALLOWED, USER_RIGHT_REFUSED or USER_RIGHT_DEFAULT)
```

Renvoie : bool (False if the class is locked or if a value is not conform)

#### `change_category`

```python
change_category(userClass: type)
```

```text
create the same account in another category: same name, same password, same PIN code, same person, same rights changed for this person
```

Renvoie : instance of userClass (False if it is not a class of user)

#### `set_user_age`

```python
set_user_age(age: int)
```

```text
method used by UserManager for write the age of the person linked to the account
(the age is not an information of the account: it is never saved, and the account does not change)
```

Renvoie : bool

#### `is_old_enough`

```python
is_old_enough(minimumAge: int)
```

```text
know if the user has at least an age (example: a film)
```

Renvoie : bool (False if its age is not known, or if the account is disabled)

#### `set_password`

```python
set_password(password: str)
```

```text
choose the password of the user: only its fingerprint is kept
```

Renvoie : bool (False if the class is locked or if the password is not conform)

#### `check_password`

```python
check_password(password: str)
```

```text
check the password of the user
```

Renvoie : bool

#### `set_pin`

```python
set_pin(pin: str)
```

```text
choose the PIN code of the user, which gives back a locked session: only its fingerprint is kept
```

Renvoie : bool (False if the class is locked or if the PIN code is not conform)

#### `check_pin`

```python
check_pin(pin: str)
```

```text
check the PIN code of the user
```

Renvoie : bool

#### `remove_pin`

```python
remove_pin()
```

```text
remove the PIN code of the user: only its password gives back a locked session
```

Renvoie : bool (False if the class is locked or if the user has no PIN code)

#### `get_saved_data`

```python
get_saved_data()
```

```text
method used by the class which saves the accounts: the data of to_dict, with the fingerprints of the password and of the PIN code
```

Renvoie : dict ({} if the class is not conform)

#### `set_saved_data`

```python
set_saved_data(data: dict)
```

```text
method used by the class which saves the accounts: take back the fingerprints of the password and of the PIN code, after __init_from_dict__
```

Renvoie : bool (False if the data is not conform)

**Méthodes de ses mères réécrites par cette classe** : `get_restored_attributes_names`, `restore_informations`, `clone`, `update`, `to_dict`, `from_dict`

## UserConsole

Fichier : [`classes/users/userConsole.py`](../../../classes/users/userConsole.py) · Hérite de : `MainClass`

```text
class which manages the accounts in a terminal, for a computer without screen

    used by userLauncher.py, on the computer which keeps the accounts (example: a Raspberry Pi used by ssh)

        python userLauncher.py                    creates the first administrator, then shows the accounts
        python userLauncher.py create             creates an account
        python userLauncher.py password tetrew    gives a new password, for an administrator who has lost it

    the password is asked by the program, it is never written in the command: the commands stay in the history of the terminal
```

**Méthodes ajoutées par cette classe**

#### `run`

```python
run(arguments: list, storagePath: str = '')
```

```text
method used by userLauncher.py for execute a command
(storagePath: "" for the usual accounts)
```

Renvoie : int (exit code of the program, 0: success)

#### `create_user`

```python
create_user(manager: UserManager, isFirst: bool)
```

```text
ask the values of an account and create it
```

Renvoie : bool

#### `reset_password`

```python
reset_password(manager: UserManager, userName: str)
```

```text
ask a new password and give it to an account
```

Renvoie : bool

#### `ask`

```python
ask(name: str, *values)
```

```text
ask a text to the user
```

Renvoie : str

#### `ask_system_password`

```python
ask_system_password(manager: UserManager, userName: str)
```

```text
ask the password of the user of the computer, for the first account
```

Renvoie : str ("" if the user wants to choose another one, or if it can not be used)

#### `ask_password`

```python
ask_password()
```

```text
ask a password two times, it is not shown
```

Renvoie : str ("" if it is not conform)

#### `write`

```python
write(name: str, *values)
```

```text
write a text in the terminal
```

Renvoie : None

## UserIdentifier

Fichier : [`classes/users/userIdentifiers/userIdentifier.py`](../../../classes/users/userIdentifiers/userIdentifier.py) · Hérite de : `MainClass`

```text
mother of the classes which login the users: the interfaces only know these methods

    two daughters:
        UserManager: the accounts are on this computer (homeAutomationSystem)
        UserClient: the accounts are on homeAutomationSystem, this program asks it by the network

    an interface (window, web page...) works with the two, without know which one it uses

    example:
        session = identifier.login("tetrew", "my long password")

        if session is not False:
            identifier.check_right(session.userSessionToken, USER_RIGHT_OPEN_DOORS)
            identifier.check_session(session.userSessionToken)
            identifier.logout(session.userSessionToken)

    login and change_password are slow on purpose: never call them in the thread of a window
    no method raises an exception
```

**Méthodes ajoutées par cette classe**

#### `get_right_manager`

```python
get_right_manager()
```

```text
get the class which knows the rights and checks them
(created at the first use, with the rights of the core)
```

Renvoie : UserRightManager

#### `set_right_manager`

```python
set_right_manager(rightManager: UserRightManager)
```

```text
choose the class which checks the rights (log, daughter written by the program...)
```

Renvoie : bool

#### `is_allowed`

```python
is_allowed(sessionToken: str, rightName: str)
```

```text
know if the user of a session has a right now, without event: for choose what is shown
(the session is asked again to the computer which keeps the accounts: a right which was just removed is refused)
```

Renvoie : bool

#### `check_right`

```python
check_right(sessionToken: str, rightName: str)
```

```text
method used when the user of a session does something which needs a right: a refusal gives an event, see on_event of the UserRightManager
(the session is asked again to the computer which keeps the accounts: a right which was just removed is refused)
```

Renvoie : bool

#### `is_old_enough`

```python
is_old_enough(sessionToken: str, minimumAge: int)
```

```text
know if the user of a session has at least an age (example: a film)
```

Renvoie : bool (False if its age is not known, or if the session is locked)

#### `is_available`

```python
is_available()
```

```text
know if the accounts can be asked now: if not, a refused login does not mean that the password is wrong
```

Renvoie : bool

#### `login`

```python
login(userName: str, password: str, userAddress: str = '', stayConnected: bool = False)
```

```text
open a session with a name and a password
(userAddress: address of the visitor, "" for the screen of this computer)
```

Renvoie : UserSession (with its token, False if the login is refused)

#### `check_session`

```python
check_session(sessionToken: str)
```

```text
find again the session of a token, with the current category of its user
```

Renvoie : UserSession (False if the session is expired, closed, or if the account is removed or disabled)

#### `logout`

```python
logout(sessionToken: str)
```

```text
close a session
```

Renvoie : bool (False if the session does not exist)

#### `lock_session`

```python
lock_session(sessionToken: str)
```

```text
lock a session without close it (example: nobody touches the screen anymore): it has no right before unlock_session
```

Renvoie : bool (False if the session does not exist)

#### `unlock_session`

```python
unlock_session(sessionToken: str, password: str)
```

```text
give back its rights to a locked session, with the password of its user: the wrong passwords are counted as for a login
```

Renvoie : UserSession (False if the password is refused, or if the session does not exist anymore: login opens then a new one)

#### `get_waiting_time`

```python
get_waiting_time(userName: str, userAddress: str = '')
```

```text
know how long a user must wait before a new try, after too many wrong passwords
```

Renvoie : int (in seconds, 0: no wait)

#### `change_password`

```python
change_password(sessionToken: str, password: str, newPassword: str)
```

```text
method used by a connected user for change its own password: its other sessions are closed
```

Renvoie : bool (False if the current password is wrong or if the new one is not conform)

#### `unlock_session_with_pin`

```python
unlock_session_with_pin(sessionToken: str, pin: str)
```

```text
give back its rights to a locked session, with the PIN code of its user: after too many wrong codes, only the password is accepted
```

Renvoie : UserSession (False if the PIN code is refused, or if the session does not exist anymore: the password is then needed)

#### `can_use_pin`

```python
can_use_pin(sessionToken: str)
```

```text
know if the user of a session can give its PIN code
```

Renvoie : bool (False without PIN code, after too many wrong codes, or if the session does not exist anymore)

#### `change_pin`

```python
change_pin(sessionToken: str, password: str, newPin: str)
```

```text
method used by a connected user for choose its PIN code, with its password
```

Renvoie : bool (False if the password is wrong or if the PIN code is not conform)

#### `remove_pin`

```python
remove_pin(sessionToken: str)
```

```text
method used by a connected user for remove its PIN code
```

Renvoie : bool (False if the session does not exist or is locked, or if there is no PIN code)

#### `get_person_information`

```python
get_person_information(sessionToken: str, informationName: str, readerName: str, readerKind: str = 'application')
```

```text
method used by a program for read an information or a preference of the connected person: the administrator chooses what each program can read
(informationName: one of PERSON_INFORMATIONS or the name of a preference. readerName: name of the program)

    example:
        identifier.get_person_information(session.userSessionToken, "age", "films")
```

Renvoie : value (None if it is not known, if the access is refused, or if the session is locked)

#### `set_person_preference`

```python
set_person_preference(sessionToken: str, preferenceName: str, value, readerName: str, readerKind: str = 'application')
```

```text
method used by a program for write a preference of the connected person, only one that it added itself: see add_person_preference
```

Renvoie : bool

#### `ask_person_access`

```python
ask_person_access(informationsNames: list, readerName: str, readerKind: str = 'application')
```

```text
method used by a program for ask to read informations: the administrator chooses in the interface

    example:
        identifier.ask_person_access(["age", "filmStyles"], "films")
```

Renvoie : bool (True: the request is saved, not accepted)

#### `add_person_preference`

```python
add_person_preference(preference: PersonPreference, readerName: str, readerKind: str = 'application')
```

```text
method used by a program for add its own preference, shown to the users with the others
(the program becomes its owner: it can always read it and write it. It can call this method at each start)
```

Renvoie : bool (False if it is not conform, or if its name is already used)

## UserRight

Fichier : [`classes/users/userRight.py`](../../../classes/users/userRight.py) · Hérite de : `MainClass`

```text
class which describes something that a user can be allowed to do: control the lights, open the doors...

    who has the right, in this order:
        1. an administrator has all the rights
        2. nobody else has a right reserved to the administrators (userRightIsForAdmin)
        3. the administrator can refuse or allow a right to one person: userRefusedRights and userAllowedRights of its account
        4. else, the categories of userRightCategories have the right, with their daughters, if the person has the minimum age

    userRightMinimumAge is checked by UserRightManager, which also knows the ages chosen by the administrator: see set_right_minimum_age
        a person whose age is not known does not have a right with a minimum age, except if the administrator allows it to this person

    the rights of the core are in USER_RIGHTS of globalValues, UserRightManager knows them all and checks them

    a mod adds its own right: a daughter of this class, which only changes the basic values of its __init__, registered in the ClassRegistry
    it can also write again is_allowed_for, for example for a right which is only given during the day

    example:
        right = UserRight(userRightName="playMusic", userRightText="Ecouter la musique", userRightCategories=["Invited", "SuperUser"])
        right.is_allowed_for(session)
```

**Paramètres de création ajoutés par cette classe**

- `userRightName: str = ''`
- `userRightText: str = ''`
- `userRightCategories: list = None`
- `userRightIsForAdmin: bool = False`
- `userRightMinimumAge: int = 0`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `userRightName` | oui | name of the right, used by the programs and kept in the accounts (str) |
| `userRightText` | oui | short text shown to the administrator, the name is shown if it is empty (str) |
| `userRightCategories` | oui | categories of users which have the right by default, with their daughters (list(str)) |
| `userRightIsForAdmin` | oui | allow to know if the right is reserved to the administrators: it can not be given to one person (bool) |
| `userRightMinimumAge` | oui | age needed for have the right, 0 for everybody: an administrator can choose another one (int) |

**Méthodes ajoutées par cette classe**

#### `get_shown_text`

```python
get_shown_text()
```

```text
get the text shown to the administrator
```

Renvoie : str (the name of the right if it has no text)

#### `is_default_for`

```python
is_default_for(user)
```

```text
know if the category of a user has the right, without the changes made for this person
(user: User or UserSession, a disabled account and an expired session have no right)
```

Renvoie : bool

#### `is_allowed_for`

```python
is_allowed_for(user)
```

```text
know if a user has the right, see the order at the beginning of the class
(user: User or UserSession, a disabled account and an expired session have no right)
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## UserServer

Fichier : [`classes/users/userServer.py`](../../../classes/users/userServer.py) · Hérite de : `MainClass`

```text
class which answers to the other programs about the accounts, on homeAutomationSystem

    it uses the NetworkServer of the program: the messages are already encrypted and signed, and their sender is known
    the answers are given by a thread: a login is slow, and the other messages do not wait for it

    the other programs can login, check, close a session and change the password of a connected user
    they can not create accounts or change categories: it is done on homeAutomationSystem

    example:
        class HomeServer(NetworkServer):
            def on_message(self, message):
                if userServer.receive_message(message) == False:
                    ...   # the message does not speak about the accounts

        userServer.start(manager, server)
```

**Méthodes ajoutées par cette classe**

#### `start`

```python
start(userIdentifier: UserIdentifier, networkServer: NetworkServer)
```

```text
start to answer
(userIdentifier: usually the UserManager, networkServer: used for send the answers)
```

Renvoie : bool (False if it is already started, or if a value is not conform)

#### `stop`

```python
stop()
```

```text
stop to answer, after the requests in progress
```

Renvoie : bool (False if it is not started)

#### `is_running`

```python
is_running()
```

```text
know if the class answers to the other programs
```

Renvoie : bool

#### `receive_message`

```python
receive_message(message: Message)
```

```text
method used in on_message of the server: a request about the accounts waits its turn
```

Renvoie : bool (False if the message does not speak about the accounts)

#### `answer_requests`

```python
answer_requests(requests: Queue)
```

```text
method executed by the thread: it answers to the requests, one after the other
```

#### `get_answer`

```python
get_answer(clientName: str, action: str, values: dict)
```

```text
execute a request
(clientName: name of the program which asks: two programs never share the same address, and never have the one of the screen of this computer)
```

Renvoie : dict or bool or int (None if the request is not conform)

#### `get_session_answer`

```python
get_session_answer(session)
```

```text
write a session in an answer, with its token
```

Renvoie : dict (False without session)

#### `get_person_answer`

```python
get_person_answer(clientName: str, action: str, values: dict)
```

```text
method used by get_answer for execute a request about the persons
(the program which asks is always seen as a system: it can not take the accesses of an application of this computer)
(the birth date and the path of the picture never leave this computer, even if the administrator allowed them)
```

Renvoie : value of the information or bool (None if the request is not conform or refused)

#### `get_reader_name`

```python
get_reader_name(clientName: str, readerName: str)
```

```text
get the name of a program of another computer, which can not take the name of another one
```

Renvoie : str (name of the system, then name of its application)

## UserSession

Fichier : [`classes/users/userSession.py`](../../../classes/users/userSession.py) · Hérite de : `MainClass`

```text
class which describes the connection of a user to a program, from its login to its logout

    the session has a token: a long random text given only to the program of the user, it replaces the password after the login
        it is never in to_dict, to_json, to_bytes, in the text of the class, in an event or in an error
        only its fingerprint is saved: somebody who reads the saved sessions can not use them

    the end of the session is given by timeToLive (see isExpired)
    a locked session (userSessionIsLocked) stays open but gives no right: its user must write its password again, see lock_session of the UserManager

    the other programs receive the age of the user in its session, never its birth date
```

**Paramètres de création ajoutés par cette classe**

- `userSessionToken: str = ''`
- `userName: str = ''`
- `userCategories: list = None`
- `userAddress: str = ''`
- `userAllowedRights: list = None`
- `userRefusedRights: list = None`
- `userSessionIsLocked: bool = False`
- `userAge: int = -1`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `userSessionToken` | oui | secret text of the session, "" if it is not known by this instance (str) |
| `userName` | oui | name of the connected user (str) |
| `userCategories` | oui | category of the user at the last check, then its mothers: the user has the rights of all of them (list) |
| `userAddress` | oui | where the user is connected, "" for the screen of this computer (str) |
| `userAllowedRights` | oui | names of the rights given to this person, which its category does not have, at the last check (list(str)) |
| `userRefusedRights` | oui | names of the rights taken from this person, which its category has, at the last check (list(str)) |
| `userSessionIsLocked` | oui | allow to know if the session waits the password of its user, it has no right before (bool) |
| `userAge` | oui | age of the user at the last check, -1 if it is not known (int) |
| `userSessionFingerprint` | non | fingerprint of the token, it allows to recognize the session without show the token (str) |
| `userCategory` | non | category of the user, "" if it is not known (str) |

**Méthodes ajoutées par cette classe**

#### `set_session_token`

```python
set_session_token(value: str)
```

```text
set the token and its fingerprint
```

#### `has_category`

```python
has_category(category: str)
```

```text
know if the connected user has the rights of a category
```

Renvoie : bool (False if the session is expired or locked)

#### `is_old_enough`

```python
is_old_enough(minimumAge: int)
```

```text
know if the connected user has at least an age (example: a film)
```

Renvoie : bool (False if its age is not known, or if the session is expired or locked)

**Méthodes de ses mères réécrites par cette classe** : `get_restored_attributes_names`, `restore_informations`, `clone`, `update`, `to_dict`, `from_dict`

## UserStorage

Fichier : [`classes/users/userStorages/userStorage.py`](../../../classes/users/userStorages/userStorage.py) · Hérite de : `MainClass`

```text
class which keeps the accounts and the sessions, in the memory of the program

    everything is lost at the end of the program: for keep the accounts, a daughter writes them somewhere (see EncryptedUserStorage)

    for write a daughter, two ways:
        one file or one text: write again read_data, write_data and is_ready
        a database: write again is_ready, read_users, save_user, remove_user, read_sessions, save_session, change_session_lock and remove_session

    UserManager only uses these methods: nothing else has to be modified

    no method raises an exception, they return None or False if the accounts can not be read or written
```

**Méthodes ajoutées par cette classe**

#### `get_class_registry`

```python
get_class_registry()
```

```text
get the registry which knows the categories of users
```

Renvoie : ClassRegistry

#### `set_class_registry`

```python
set_class_registry(registry: ClassRegistry)
```

```text
give the registry of the mods, if one of them adds a category of users
```

Renvoie : bool

#### `is_ready`

```python
is_ready()
```

```text
know if the accounts can be read and written now
```

Renvoie : bool

#### `read_data`

```python
read_data()
```

```text
read all the accounts and all the sessions
```

Renvoie : dict ({"users": list(dict), "sessions": list(dict)}, None if they can not be read)

#### `write_data`

```python
write_data(data: dict)
```

```text
write all the accounts and all the sessions
```

Renvoie : bool

#### `change_data`

```python
change_data(method, *values)
```

```text
read the data, change it and write it, without another change at the same time
(method: it receives the data then the values, and returns True if the data must be written)
```

Renvoie : bool (False if nothing is written)

#### `read_users`

```python
read_users()
```

```text
read the accounts, with the fingerprints of their passwords
```

Renvoie : list(User) (None if they can not be read: it does not mean that there is no account)

#### `build_user`

```python
build_user(userData: dict)
```

```text
method used by read_users for create an account from its saved data, in the class of its category
(category of a mod which is not here anymore: the account becomes Invited, never more rights than expected)
```

Renvoie : User (None if the data is not conform)

#### `save_user`

```python
save_user(user: User)
```

```text
add an account, or replace the one with the same name
```

Renvoie : bool

#### `remove_user`

```python
remove_user(userName: str)
```

```text
remove an account and its sessions
```

Renvoie : bool (False if the account does not exist)

#### `put_user`

```python
put_user(data: dict, userData: dict)
```

```text
method used by save_user for change the data
```

Renvoie : bool

#### `take_user`

```python
take_user(data: dict, key: str)
```

```text
method used by remove_user for change the data
```

Renvoie : bool

#### `read_sessions`

```python
read_sessions()
```

```text
read the sessions, without their tokens
```

Renvoie : list(UserSession) (None if they can not be read)

#### `save_session`

```python
save_session(session: UserSession)
```

```text
add a session, the expired ones are removed at the same time
```

Renvoie : bool

#### `remove_session`

```python
remove_session(sessionFingerprint: str)
```

```text
remove a session
```

Renvoie : bool (False if the session does not exist)

#### `put_session`

```python
put_session(data: dict, sessionData: dict, expiredFingerprints: list)
```

```text
method used by save_session for change the data
```

Renvoie : bool

#### `change_session_lock`

```python
change_session_lock(sessionFingerprint: str, isLocked: bool)
```

```text
lock or unlock a saved session, nothing else changes: its end stays the same
(a session closed by another program at the same time never comes back)
```

Renvoie : bool (False if the session does not exist)

#### `put_session_lock`

```python
put_session_lock(data: dict, sessionFingerprint: str, isLocked: bool)
```

```text
method used by change_session_lock for change the data
```

Renvoie : bool

#### `take_session`

```python
take_session(data: dict, sessionFingerprint: str)
```

```text
method used by remove_session for change the data
```

Renvoie : bool

## EncryptedUserStorage

Fichier : [`classes/users/userStorages/encryptedUserStorage.py`](../../../classes/users/userStorages/encryptedUserStorage.py) · Hérite de : `UserStorage`

```text
class which keeps the accounts and the sessions in an encrypted file

    the accounts are kept on only one computer (homeAutomationSystem): the other programs ask it with UserClient

    the file is encrypted with its own key, in the same folder: the secret key of the network can be changed without lose the accounts
    several programs of the same computer can use the same file: only one changes it at the same time

    example:
        storage = EncryptedUserStorage(storagePath=EncryptedUserStorage.get_users_path())
        storage.open()

        manager = UserManager(readOnly=False)
        manager.open(storage)
```

**Paramètres de création ajoutés par cette classe**

- `storagePath: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `storagePath` | oui | path of the encrypted file (str) |

**Méthodes ajoutées par cette classe**

#### `get_users_path` *(statique)*

```python
get_users_path(name: str = 'sen')
```

```text
get the path of the file of the accounts, or of another file of its folder

    example:
        "/home/tetrew/.senna/users/users.sen"
```

Renvoie : str

#### `lock_file` *(statique)*

```python
lock_file(openedFile)
```

```text
forbid a file to the other programs, until it is closed
```

Renvoie : bool (False if another program uses it)

#### `open`

```python
open(secretKey: str = None)
```

```text
give the key of the file, the first time the folder and the key are created
(secretKey: None for the key written beside the file)
```

Renvoie : bool (False if the key is missing or if the file can not be read with it)

#### `load_key`

```python
load_key(keyPath: str)
```

```text
read the key of the file, or create it if there is no account yet
```

Renvoie : str ("" if the key is missing)

#### `try_read_data`

```python
try_read_data()
```

```text
method used by read_data for read the file once
```

Renvoie : dict ({"users": list(dict), "sessions": list(dict)}, None if they can not be read)

#### `lock_storage`

```python
lock_storage()
```

```text
wait the end of the change of another program, then forbid the others
```

Renvoie : file (None if another program is too long)

**Méthodes de ses mères réécrites par cette classe** : `is_ready`, `read_data`, `write_data`, `change_data`, `update`, `to_dict`, `from_dict`

## Invited

Fichier : [`classes/users/invited.py`](../../../classes/users/invited.py) · Hérite de : `User`

```text
class which describes the account of a guest

    the guest looks at the home page and uses the widgets, sees the measures and controls the lights, see USER_RIGHTS of globalValues
```

## PasswordTool

Fichier : [`classes/tools/passwordTools/passwordTool.py`](../../../classes/tools/passwordTools/passwordTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functinality of a password tool

    (a password is never saved: only its fingerprint is, and nobody can find the password again from it)
    (the fingerprint is slow to compute on purpose, about half a second on a Raspberry Pi: call it in a thread if a window is open)

    example:
        passwordHash = PasswordTool.create_password_hash("my long password")

        PasswordTool.check_password("my long password", passwordHash)   # True
        PasswordTool.check_password("other password", passwordHash)     # False
```

**Méthodes ajoutées par cette classe**

#### `get_password_bytes` *(statique)*

```python
get_password_bytes(password: str)
```

```text
get the bytes of a password, the same on all the computers: an accent can be written in two ways
```

Renvoie : bytes (b"" if the text can not be written in bytes)

#### `create_password_hash` *(statique)*

```python
create_password_hash(password: str)
```

```text
create the fingerprint of a password: the only value to save

    example:
        "scrypt$15$8$3$<salt>$<fingerprint>"
```

Renvoie : str ("" if the password is not conform)

#### `check_password` *(statique)*

```python
check_password(password: str, passwordHash: str)
```

```text
check if a password is the one of a fingerprint
```

Renvoie : bool

#### `create_text_hash` *(statique)*

```python
create_text_hash(text: str)
```

```text
create the fingerprint of a secret text already checked: a password or a PIN code
```

Renvoie : str ("" if it fails)

#### `check_text_hash` *(statique)*

```python
check_text_hash(text: str, textHash: str)
```

```text
check if a secret text already checked is the one of a fingerprint
```

Renvoie : bool

#### `is_password_hash_old` *(statique)*

```python
is_password_hash_old(passwordHash: str)
```

```text
know if a fingerprint was created with other values than the current ones: it must be created again at the next login
```

Renvoie : bool (False if the text is not a fingerprint)

#### `read_password_hash` *(statique)*

```python
read_password_hash(passwordHash: str)
```

```text
read the values of a fingerprint
```

Renvoie : dict ({"cost": int, "blocks": int, "passes": int, "salt": bytes, "result": bytes}, {} if the text is not a fingerprint)

#### `compute_password_hash` *(statique)*

```python
compute_password_hash(password: str, salt: bytes, cost: int, blocks: int, passes: int)
```

```text
compute the fingerprint of a password (slow on purpose)
```

Renvoie : bytes (b"" if it fails: not enough memory...)

#### `create_pin_hash` *(statique)*

```python
create_pin_hash(pin: str)
```

```text
create the fingerprint of a PIN code: the only value to save
```

Renvoie : str ("" if the PIN code is not conform)

#### `check_pin` *(statique)*

```python
check_pin(pin: str, pinHash: str)
```

```text
check if a PIN code is the one of a fingerprint
```

Renvoie : bool

## SuperUser

Fichier : [`classes/users/superUser.py`](../../../classes/users/superUser.py) · Hérite de : `User`

```text
class which describes the account of a person who lives in the house

    this person also starts and stops the applications, and chooses the widgets
```

## UserClient

Fichier : [`classes/users/userIdentifiers/userClient.py`](../../../classes/users/userIdentifiers/userClient.py) · Hérite de : `UserIdentifier`

```text
class which asks to homeAutomationSystem to login the users, by the network

    it has the same methods as UserManager: an interface works in the same way on all the computers of the project
    it uses the NetworkClient of the program: the messages are encrypted and signed

    never call its methods in on_message or on_event of the client: the answer could not be received

    example:
        class MediaClient(NetworkClient):
            def on_message(self, message):
                if userClient.receive_message(message) == False:
                    ...   # the message does not speak about the accounts

        userClient.start(client)
        session = userClient.login("tetrew", "my long password")
```

**Méthodes ajoutées par cette classe**

#### `start`

```python
start(networkClient: NetworkClient)
```

```text
choose the client which sends the requests
```

Renvoie : bool

#### `receive_message`

```python
receive_message(message: Message)
```

```text
method used in on_message of the client: the answer is given to the method which waits for it
```

Renvoie : bool (False if the message does not speak about the accounts)

#### `ask`

```python
ask(action: str, values: dict)
```

```text
send a request and wait its answer
```

Renvoie : dict or bool or int (None without answer)

#### `read_session`

```python
read_session(answer)
```

```text
create the session described by an answer
```

Renvoie : UserSession (False if the answer does not contain a session)

**Méthodes de ses mères réécrites par cette classe** : `is_available`, `login`, `check_session`, `logout`, `lock_session`, `unlock_session`, `get_waiting_time`, `change_password`, `unlock_session_with_pin`, `can_use_pin`, `change_pin`, `remove_pin`, `get_person_information`, `set_person_preference`, `ask_person_access`, `add_person_preference`

## UserManager

Fichier : [`classes/users/userIdentifiers/userManager.py`](../../../classes/users/userIdentifiers/userManager.py) · Hérite de : `UserIdentifier`

```text
class which manages the accounts: creation, login, sessions, categories

    it works on the computer which keeps the accounts (homeAutomationSystem), the other programs use UserClient
    the accounts are written by a UserStorage, given to open: another storage (database...) does not change this class

    security:
        a password is never kept, written in a log, in an event or in an error
        after too many wrong passwords, the next tries are refused during a pause, longer at each new error
        an unknown name and a wrong password give the same answer, after the same duration
        the last administrator can not be removed, disabled, or lose its category

    an account can be linked to a person, see set_user_person: its age is given to the other programs with its session, never its birth date

    the methods of the accounts (create_user, set_user_category...) do not check who calls them: the interface must check it with check_right and USER_RIGHT_MANAGE_USERS

    example:
        manager = UserManager(readOnly=False)
        manager.open(storage)

        if manager.has_users() == False:
            manager.create_first_administrator("tetrew", "my long password")

        session = manager.login("tetrew", "my long password")
```

**Paramètres de création ajoutés par cette classe**

- `logFilePath: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `logFilePath` | oui | path of the log of the logins and of the changes of the accounts, "" for no log (str) |

**Méthodes ajoutées par cette classe**

#### `create_computer_manager` *(statique)*

```python
create_computer_manager(usersDirectory: str)
```

```text
method used by the interfaces (home page, browser) for manage the accounts kept in a folder of this computer
(if the accounts can not be read, nobody is accepted: see is_available)
```

Renvoie : UserManager

#### `open`

```python
open(storage: UserStorage)
```

```text
choose where the accounts are kept
```

Renvoie : bool (False if the class is locked or if the storage is not ready)

#### `has_users`

```python
has_users()
```

```text
know if an account exists, if not the first administrator must be created
```

Renvoie : bool (True if the accounts can not be read: nobody can become the first administrator because of a damaged file)

#### `get_users`

```python
get_users()
```

```text
get the accounts in the order of the alphabet, without the fingerprints of their passwords
```

Renvoie : list(User) (None if they can not be read)

#### `get_user`

```python
get_user(userName: str)
```

```text
get an account, without the fingerprint of its password
```

Renvoie : User (None if it does not exist)

#### `create_first_administrator`

```python
create_first_administrator(userName: str, password: str)
```

```text
create the first account, only on the screen or in a terminal of this computer: never from the network
```

Renvoie : bool (False if an account already exists)

#### `check_system_password`

```python
check_system_password(password: str)
```

```text
method used before create_first_administrator: the first account can have the name and the password of the user of the computer
(only for the first account, and with the same pauses as a login: nobody can use senna for guess the password of the computer)
```

Renvoie : bool (None if the computer can not check it, or if an account already exists)

#### `create_user`

```python
create_user(userName: str, password: str, userCategory: str = 'Invited')
```

```text
create an account
```

Renvoie : bool (False if the name is already used, or if a value is not conform)

#### `remove_user`

```python
remove_user(userName: str)
```

```text
remove an account and close its sessions
```

Renvoie : bool (False if it does not exist, or if it is the last administrator)

#### `set_user_category`

```python
set_user_category(userName: str, userCategory: str)
```

```text
change the rights of an account, its sessions receive them immediately
```

Renvoie : bool (False if it does not exist, or if it is the last administrator)

#### `set_user_right`

```python
set_user_right(userName: str, rightName: str, state: str)
```

```text
change a right for one person, its sessions receive it immediately
(state: USER_RIGHT_ALLOWED, USER_RIGHT_REFUSED, or USER_RIGHT_DEFAULT for take back the one of its category)
(the account only keeps what is different from its category: the other rights follow it if it changes)

    example:
        manager.set_user_right("lea", USER_RIGHT_OPEN_DOORS, USER_RIGHT_ALLOWED)
```

Renvoie : bool (False if the account or the right is unknown, or if the right can not be changed for this person)

#### `reset_user_rights`

```python
reset_user_rights(userName: str)
```

```text
give back to a person all the rights of its category
```

Renvoie : bool (False if the account does not exist)

#### `get_user_rights`

```python
get_user_rights(user: User)
```

```text
get the rights of a person, without regard to the state of its account: for show them to the administrator
(a disabled account has no right, but the administrator must see the ones it will have)
```

Renvoie : dict ({name of the right: bool})

#### `get_changeable_rights`

```python
get_changeable_rights(user: User)
```

```text
get the rights that an administrator can change for a person
```

Renvoie : list(UserRight) (\[\] for an administrator: it has all the rights)

#### `set_user_active`

```python
set_user_active(userName: str, isActive: bool)
```

```text
allow or forbid the login of an account without remove it, the sessions of a disabled account are closed
```

Renvoie : bool (False if it does not exist, or if it is the last administrator)

#### `reset_password`

```python
reset_password(userName: str, newPassword: str)
```

```text
method used by an administrator when a user has lost its password: all the sessions of this user are closed, and its PIN code is removed
```

Renvoie : bool

#### `get_categories`

```python
get_categories()
```

```text
get the categories proposed for an account: the ones of the core, then the ones of the mods
```

Renvoie : list(str)

#### `get_category_class`

```python
get_category_class(category: str)
```

```text
get the class of a category
```

Renvoie : type (None if it is not one of get\_categories)

#### `hide_password`

```python
hide_password(user: User)
```

```text
get the copy of an account that an interface can receive, without the fingerprint of the password
```

Renvoie : User (in the class of its category)

#### `is_last_administrator`

```python
is_last_administrator(user: User)
```

```text
know if nobody could manage the accounts without this user
```

Renvoie : bool

#### `read_users`

```python
read_users()
```

```text
read the accounts with the fingerprints of their passwords, never give them to an interface
```

Renvoie : list(User) (None if they can not be read)

#### `find_user`

```python
find_user(userName: str)
```

```text
find an account with the fingerprint of its password, never give it to an interface
```

Renvoie : User (which can be modified, None if it does not exist)

#### `save_password`

```python
save_password(user: User, newPassword: str, keptFingerprint: str = '')
```

```text
change the password of an account, then close its sessions
(keptFingerprint: session which stays open)
```

Renvoie : bool

#### `get_person_manager`

```python
get_person_manager()
```

```text
get the class which keeps the persons
(created at the first use, without storage: see create_computer_manager)
```

Renvoie : PersonManager

#### `set_person_manager`

```python
set_person_manager(personManager: PersonManager)
```

```text
choose the class which keeps the persons
```

Renvoie : bool

#### `set_user_person`

```python
set_user_person(userName: str, personUuid: str)
```

```text
link an account to a person, or remove this link with ""
(a person only has one account)

    example:
        manager.set_user_person("lea", lea.uuid)
```

Renvoie : bool (False if the account or the person is unknown, or if the person already has another account)

#### `remove_person`

```python
remove_person(personUuid: str)
```

```text
remove a person, and its link with its account: the account stays
```

Renvoie : bool (False if the person is unknown or can not be removed)

#### `save_user_person`

```python
save_user_person(user: User, personUuid: str, personName: str, state: str)
```

```text
method used by set_user_person for save the link, with its event
```

Renvoie : bool

#### `get_user_person`

```python
get_user_person(userName: str)
```

```text
get the person linked to an account
```

Renvoie : Person (None without person)

#### `get_person_user`

```python
get_person_user(personUuid: str)
```

```text
get the account linked to a person, without the fingerprint of its password
```

Renvoie : User (None without account)

#### `get_user_age`

```python
get_user_age(user: User)
```

```text
get the age of the person linked to an account
```

Renvoie : int (-1 if it is not known)

#### `set_own_preference`

```python
set_own_preference(sessionToken: str, preferenceName: str, value)
```

```text
method used by the interface when a connected user changes one of its own preferences, None for erase it
(only for the interface of the core: a program uses set_person_preference)
```

Renvoie : bool

#### `get_session_person`

```python
get_session_person(sessionToken: str)
```

```text
get the uuid of the person of a session
```

Renvoie : str ("" without person, or if the session is closed or locked)

#### `check_user_password`

```python
check_user_password(userName: str, password: str, userAddress: str)
```

```text
check the password of an account, and count the errors
```

Renvoie : User (None if it is refused)

#### `get_false_hash`

```python
get_false_hash()
```

```text
get a fingerprint which is the one of nobody
```

Renvoie : str

#### `get_login_pauses`

```python
get_login_pauses()
```

```text
method used by UserMonitor for know the pauses in progress
(counter is only a key: it can contain an address, never write it or give it to an interface)
```

Renvoie : list(dict) ({"counter": tuple, "errorCount": int, "user": User (None if the name is not the one of an account)})

#### `get_errors_limits`

```python
get_errors_limits(userName: str, userAddress: str)
```

```text
get the counters of errors of a try, with the number of errors that each one accepts
```

Renvoie : dict ({counter: int})

#### `add_login_error`

```python
add_login_error(userName: str, userAddress: str)
```

```text
count a wrong password, and start a pause if there are too many
```

#### `open_session`

```python
open_session(user: User, userAddress: str, stayConnected: bool)
```

```text
method used by login for create and save a session
```

Renvoie : UserSession (with its token, False if it can not be saved)

#### `get_session_values`

```python
get_session_values(user: User)
```

```text
get what a session receives from its account: category, rights, age
(the minimum ages are only known on this computer: the session says to the other programs what the age of the user changes)
```

Renvoie : dict

#### `read_sessions`

```python
read_sessions()
```

```text
read all the sessions, without their tokens: never give them to an interface
```

Renvoie : list(UserSession) (None if they can not be read)

#### `close_sessions`

```python
close_sessions(user: User, keptFingerprint: str = '')
```

```text
close the sessions of an account
(keptFingerprint: session which stays open)
```

#### `add_pin_error`

```python
add_pin_error(user: User, userName: str)
```

```text
count a wrong PIN code: after too many ones, only the password is accepted
(the right password or the right PIN code put the count back to 0)
```

Renvoie : None

#### `on_event`

```python
on_event(event: Event)
```

```text
method called for each event and each error, a daughter writes it again for react (alert, send to the other programs...)
(the event never contains a password, a token or an address)
```

#### `get_event_classes`

```python
get_event_classes()
```

```text
get the classes of the events and of the errors created by the manager
(imported here: these classes import User)
```

Renvoie : dict ({operation: class})

#### `emit_user_event`

```python
emit_user_event(operation: str, user: User = None, subEvent: str = '', **values)
```

```text
create an event, write it in the log and give it to on_event
(without user, the name written by the visitor is not kept: some people write their password in place of their name)
(values: attributes which only exist in this event, for example changedUserRightName)
```

Renvoie : bool (False if on\_event failed)

#### `write_log`

```python
write_log(message: str, level: str = 'INFO')
```

```text
write a message in the log of the manager
(the folder of the log is created if it does not exist, and a log too big becomes an archive)
```

Renvoie : bool (False if the manager has no log, or if the log can not be written)

**Méthodes de ses mères réécrites par cette classe** : `is_available`, `get_person_information`, `set_person_preference`, `ask_person_access`, `add_person_preference`, `login`, `change_password`, `get_waiting_time`, `check_session`, `logout`, `lock_session`, `unlock_session`, `unlock_session_with_pin`, `can_use_pin`, `change_pin`, `remove_pin`, `update`, `to_dict`, `from_dict`

## UserRightManager

Fichier : [`classes/users/userRightManager.py`](../../../classes/users/userRightManager.py) · Hérite de : `ElementManager`

```text
class which knows all the rights, and says if a user has one of them

    it is the only place which decides: the screen, the browser and the programs of the network ask it
        is_allowed: for choose what is shown, without event
        check_right, check_rights and execute: when somebody does something, a refusal gives the event UserRightRefused and a line in the log

    a right can have a minimum age, chosen with set_right_minimum_age: it does not concern the administrators, or a person who received this right (see set_user_right)
        a person whose age is not known does not have this right

    only these ages are kept on the disk, if a storage was given to open: the rights changed for one person are in its account, see set_user_right of UserManager
    a right which is unknown is always refused

    only a person needs a right: a scenario launched by its trigger, a programmed task or a remote control has no connected user
        the program then calls the manager of the devices directly: the right was checked when a person wrote the scenario or the task
        see get_actions_rights of ScenarioManager: nobody can write in a scenario what he is not allowed to do

    example:
        rights = identifier.get_right_manager()

        rights.is_allowed(session, USER_RIGHT_CONTROL_LIGHTS)
        rights.execute(session, [deviceManager.get_control_right(lamp.uuid)], deviceManager.request_value, lamp.uuid, "on", True)

        # right of a program or of a mod
        rights.add_right(UserRight(userRightName="playMusic", userRightText="Ecouter la musique", userRightCategories=["Invited", "SuperUser"]))
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `rightsCount` | non | number of known rights, with the ones of the mods (int) |

**Méthodes ajoutées par cette classe**

#### `create_computer_manager` *(statique)*

```python
create_computer_manager(usersDirectory: str)
```

```text
method used by the class which manages the accounts of a folder: the refusals are written in a log of this folder, the minimum ages in an encrypted file
```

Renvoie : UserRightManager

#### `create_core_rights` *(statique)*

```python
create_core_rights()
```

```text
create the rights of the core, see USER_RIGHTS of globalValues
```

Renvoie : dict ({name: UserRight})

#### `set_class_registry`

```python
set_class_registry(registry: ClassRegistry)
```

```text
give the registry of the mods, if one of them adds a right

    example:
        manager.set_class_registry(modManager.classRegistry)
```

Renvoie : bool

#### `get_mods_rights`

```python
get_mods_rights()
```

```text
get the rights added by the mods: daughters of UserRight written in the registry
(a mod can never replace a right of the core or of a program: this right would be given to everybody)
```

Renvoie : dict ({name: UserRight})

#### `get_rights`

```python
get_rights()
```

```text
get all the rights: the ones of the core, then the ones of the programs and of the mods
```

Renvoie : list(UserRight)

#### `get_right`

```python
get_right(rightName: str)
```

```text
get a right
```

Renvoie : UserRight (None if it is unknown)

#### `add_right`

```python
add_right(right: UserRight)
```

```text
method used by a program for add its own right
```

Renvoie : bool (False if it is not conform or if its name is already used)

#### `remove_right`

```python
remove_right(rightName: str)
```

```text
remove a right added by add_right
```

Renvoie : bool (False if it is unknown or if it is a right of the core)

#### `get_minimum_age`

```python
get_minimum_age(rightName: str)
```

```text
get the age needed for have a right: the one chosen by the administrator, else the one of the right
```

Renvoie : int (0: everybody)

#### `set_right_minimum_age`

```python
set_right_minimum_age(rightName: str, minimumAge: int)
```

```text
choose the age needed for have a right
(the interface must check before that the user can manage the accounts: USER_RIGHT_MANAGE_USERS)

    example:
        rights.set_right_minimum_age(USER_RIGHT_OPEN_DOORS, 12)
```

Renvoie : bool (False if the right is unknown, if it is reserved to the administrators, or if the age is not conform or can not be saved)

#### `read_minimum_ages`

```python
read_minimum_ages()
```

```text
read the ages chosen by the administrator, also the ones written by the other programs
(the storage is only read again if it changed. If it can not be read, the last ages known stay used)
```

Renvoie : dict ({name of the right: int})

#### `save_minimum_age`

```python
save_minimum_age(rightName: str, minimumAge: int)
```

```text
method used by set_right_minimum_age for keep an age
(without storage, it is only kept until the end of the program)
```

Renvoie : bool

#### `is_old_enough`

```python
is_old_enough(user, right: UserRight)
```

```text
know if a user has the minimum age of a right
(an administrator, and a person who received this right, do not need it)
```

Renvoie : bool (False if its age is not known)

#### `is_allowed`

```python
is_allowed(user, rightName: str)
```

```text
know if a user has a right, without event: for choose what is shown
(user: User or UserSession, False or None if nobody is connected)
```

Renvoie : bool (False if the right is unknown)

#### `check_right`

```python
check_right(user, rightName: str)
```

```text
method used when a user does something which needs a right: a refusal gives an event
(user: User or UserSession, False or None if nobody is connected)
```

Renvoie : bool (False if the right is unknown)

#### `check_rights`

```python
check_rights(user, rightsNames: list)
```

```text
method used when a user does something which needs several rights, for example launch a scenario
```

Renvoie : bool (False if one of them is refused, or without right: a forgotten right never gives an access)

#### `execute`

```python
execute(user, rightsNames: list, method, *values)
```

```text
do something for a user, only if it has all the needed rights

    example:
        rights.execute(session, scenarioManager.get_launch_rights(scenarioUuid), scenarioManager.run_scenario, scenarioUuid)
```

Renvoie : answer of the method (False if a right is refused)

#### `emit_right_event`

```python
emit_right_event(operation: str, right: UserRight = None, subEvent: str = '', **values)
```

```text
create an event about a right and emit it: it is written in the log and given to on_event
    - right: None if it is unknown
    - values: attributes which only exist in this event, for example refusedUserName
```

Renvoie : bool (False if on\_event failed)

**Méthodes de ses mères réécrites par cette classe** : `is_available`, `get_event_classes`, `get_event_text`

## UserTool

Fichier : [`classes/tools/userTools/userTool.py`](../../../classes/tools/userTools/userTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functinality of a user tool

    (it answers to simple questions about the users: it keeps nothing, and it does not know the accounts, see UserManager)
    (the fingerprints of the passwords are the work of PasswordTool)

    example:
        UserTool.get_system_user_name()                 # "senna"
        UserTool.check_user_name_conformity("tetrew")   # True
        UserTool.get_user_name_key("Tetrew") == UserTool.get_user_name_key("tetrew")   # True

        token = UserTool.create_session_token()
        fingerprint = UserTool.get_token_fingerprint(token)   # the only value to save
```

**Méthodes ajoutées par cette classe**

#### `get_user_name_key` *(statique)*

```python
get_user_name_key(name: str)
```

```text
compare two names: "Tetrew" and "tetrew" are the same account
```

Renvoie : str ("" if the name is not conform)

#### `create_session_token` *(statique)*

```python
create_session_token()
```

```text
create a new token
```

Renvoie : str

#### `get_token_fingerprint` *(statique)*

```python
get_token_fingerprint(sessionToken: str)
```

```text
get the fingerprint of a token
(a token is long and random: this fingerprint does not need to be slow, unlike the one of a password)
```

Renvoie : str ("" if the token is empty or not conform)

#### `get_system_user_name` *(statique)*

```python
get_system_user_name()
```

```text
get the name of the user of the computer who executes this program
```

Renvoie : str ("" if it is not known)

#### `check_system_password` *(statique)*

```python
check_system_password(password: str)
```

```text
ask to the computer if a password is the one of the session of this user
(the computer never gives this password, it only checks it. The answer can take a few seconds: call it in a thread if a window is open)
```

Renvoie : bool (None if the computer can not check it: PIN code, no password...)

#### `check_pam_password` *(statique)*

```python
check_pam_password(userName: str, password: str)
```

```text
method used by check_system_password on linux and macOS
```

Renvoie : bool (None if PAM can not check it)

#### `check_windows_password` *(statique)*

```python
check_windows_password(userName: str, password: str)
```

```text
method used by check_system_password on windows
(a PIN code is not a password: windows refuses it)
```

Renvoie : bool (None if windows can not check it)

## Admin

Fichier : [`classes/users/admin.py`](../../../classes/users/admin.py) · Hérite de : `SuperUser`

```text
class which describes the account of an administrator

    the administrator has the rights of a SuperUser, adds applications and mods, changes the settings and manages the accounts

    the last administrator can not be removed (see UserManager)
```
