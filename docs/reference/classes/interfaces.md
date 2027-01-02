# Référence : Interfaces d'un système

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`Interface`](#interface) · [`InterfacePages`](#interfacepages) · [`Shortcut`](#shortcut) · [`GraphicInterface`](#graphicinterface) · [`PersonPages`](#personpages) · [`ShortcutManager`](#shortcutmanager) · [`WebInterface`](#webinterface) · [`GraphicInterfaceApplication`](#graphicinterfaceapplication) · [`InterfaceMonitor`](#interfacemonitor)

## Interface

Fichier : [`classes/interfaces/interface.py`](../../../classes/interfaces/interface.py) · Hérite de : `MainClass`

```text
class mother of all the interfaces between a system and its users: graphic interface, web interface...:

    a system has an interface as a parameter, and chooses when it is open:

        homeAutomationEngine.graphicInterface = GraphicInterface(interfaceSystemName="homeAutomationEngine", readOnly=False)
        homeAutomationEngine.graphicInterface.enable()
        homeAutomationEngine.graphicInterface.interfaceState     -> "open"
        homeAutomationEngine.graphicInterface.disable()

    - the interface is opened in its own program: a crash of the interface never stops the system, and it is opened again
    - after too many crashes, the spare interface takes its place (see get_spare_command)

    for write a new kind of interface: a daughter which gives the file to start (see get_launcher_path)
```

**Paramètres de création ajoutés par cette classe**

- `interfaceName: str = ''`
- `interfaceSystemName: str = ''`
- `interfaceDirectory: str = ''`
- `interfaceLauncherPath: str = ''`
- `interfaceStartsWithSystem: bool = True`
- `interfaceIsSpared: bool = True`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `interfaceName` | oui | name of the interface, example: graphicInterface (str) |
| `interfaceSystemName` | oui | name of the system which uses the interface, example: homeAutomationEngine (str) |
| `interfaceDirectory` | oui | folder of the interface: its data folder keeps its choices and its log (empty: a folder is chosen at the first enable) (str) |
| `interfaceLauncherPath` | oui | python file which opens the interface of the system (empty: the one of senna) (str) |
| `interfaceStartsWithSystem` | oui | allow to know if the interface must be opened at the same time as the system, see start\_with\_system (bool) |
| `interfaceIsSpared` | oui | allow to know if the spare interface is opened after too many crashes (bool) |
| `interfaceState` | non | state of the interface now: closed, open, crashed or spared (the spare interface has taken its place) (str) |

**Méthodes ajoutées par cette classe**

#### `get_user_path` *(statique)*

```python
get_user_path(name: str)
```

```text
get the path of a folder of senna in the folder of the user
```

Renvoie : str

#### `enable`

```python
enable()
```

```text
method used by a system for open its interface, and keep it open: it is opened again if it crashes
(an interface already opened by the user is found again: there are never two ones)
```

Renvoie : bool (False if the class is locked, if it is already enabled, or if the program can not be started)

#### `restart`

```python
restart()
```

```text
close then open the interface, for example after a change of its parameters
```

Renvoie : bool (False if it can not be closed or opened)

#### `start_with_system`

```python
start_with_system()
```

```text
method called by a system at its start: the interface is only opened if interfaceStartsWithSystem is True
```

Renvoie : bool (True if the interface is enabled)

#### `is_enabled`

```python
is_enabled()
```

```text
know if the interface is open, or will be opened again after a crash
```

Renvoie : bool (False if nobody opened it, if the user closed it, or after too many crashes)

#### `is_open`

```python
is_open()
```

```text
know if the user has an interface now: the one of the system, or the spare one
```

Renvoie : bool

#### `get_process`

```python
get_process()
```

```text
get the program of the interface
```

Renvoie : SennaProcess (None if it is not enabled)

#### `get_interface_state`

```python
get_interface_state()
```

```text
method used by interfaceState for read the state of the program
```

Renvoie : str (see INTERFACE\_STATES)

#### `get_launcher_path`

```python
get_launcher_path()
```

```text
get the file which opens the interface, a daughter gives the one of senna when interfaceLauncherPath is empty
```

Renvoie : str ("" if there is no file)

#### `get_interface_command`

```python
get_interface_command()
```

```text
get the program of the interface: the python of senna executes the launcher, which receives the folder of the interface
```

Renvoie : list of str (\[\] if there is no launcher)

#### `get_spare_command`

```python
get_spare_command()
```

```text
method written again by a daughter which has an interface of senna: the program opened after too many crashes
```

Renvoie : list of str (\[\]: no spare interface)

#### `get_basic_directory`

```python
get_basic_directory()
```

```text
choose the folder of the interface if interfaceDirectory is empty: in the folder .senna of the user
```

Renvoie : str

#### `prepare_directory`

```python
prepare_directory()
```

```text
create the folder of the interface before its opening, a daughter writes its parameters in it
```

Renvoie : bool

#### `get_data_path`

```python
get_data_path(fileName: str = '')
```

```text
get the path of a file of the data folder of the interface ("" for the folder)
```

Renvoie : str

#### `get_interface_monitor`

```python
get_interface_monitor()
```

```text
get the class which watches the program, created the first time
```

Renvoie : InterfaceMonitor

#### `open_program`

```python
open_program(command: list)
```

```text
method used by enable for start the program, it is watched just after
```

Renvoie : bool

#### `create_process`

```python
create_process(command: list)
```

```text
create the program of the interface: if the user already opened it by hand, this one is watched
```

Renvoie : SennaProcess

#### `close_program`

```python
close_program(timeout: float)
```

```text
method used by disable for close the program: it is asked, then stopped by force if it does not answer
```

Renvoie : bool

#### `on_event`

```python
on_event(event: MainClass)
```

```text
method called for each event and each error of the interface: written again by a system for react to them, or give them to its buses

    example:
        graphicInterface.on_event = busManager.publish
```

Renvoie : None

#### `get_event_classes`

```python
get_event_classes()
```

```text
get the classes of the events and of the errors of the interface: a daughter adds its own ones
(imported here: these classes import Interface)
```

Renvoie : dict ({operation: class})

#### `receive_process_event`

```python
receive_process_event(event: MainClass, processName: str)
```

```text
method called by the InterfaceMonitor for each event of the program: the interface gives its own events
(processName: program watched now, the interface or the spare one)
```

Renvoie : None

#### `emit_interface_event`

```python
emit_interface_event(operation: str, subEvent: str = '', **values)
```

```text
create an event about the interface and give it to on_event, after its writing in the log
    - operation: key of get_event_classes
    - values: attributes which only exist in this event, for example exitCode
```

Renvoie : bool (False if on\_event failed)

**Méthodes de ses mères réécrites par cette classe** : `disable`, `update`, `to_dict`, `from_dict`

## InterfacePages

Fichier : [`classes/interfaces/graphicInterfaces/interfacePages.py`](../../../classes/interfaces/graphicInterfaces/interfacePages.py) · Hérite de : `MainClass`

```text
mother of the groups of pages added to the graphic interface

    a group of pages has its own file: the interface stays readable, and a system adds its pages without changing the ones of the core
        1. write a daughter, with get_page_methods and get_page_state
        2. write get_pages_groups again in the daughter of GraphicInterfaceApplication, and add it
        3. add the names of the pages to its window (see create_window), and their rights to get_pages_rights

    example: PersonPages
```

**Méthodes ajoutées par cette classe**

#### `start`

```python
start(application)
```

```text
choose the interface which shows the pages
```

Renvoie : bool (False if it is not an interface)

#### `get_application`

```python
get_application()
```

```text
method used by the daughters for use the interface: its window, its texts, its rights
```

Renvoie : GraphicInterfaceApplication (None before start)

#### `get_page_methods`

```python
get_page_methods()
```

```text
get the method which creates each page (the names of the pages are in HOME_PAGES)
```

Renvoie : dict ({name of the page: method})

#### `get_page_state`

```python
get_page_state(page: str)
```

```text
know if a page must be created again: all the values that it shows
```

Renvoie : list

#### `get_replacement_page`

```python
get_replacement_page(page: str)
```

```text
know which page must be shown in place of this one, if what it shows was removed
```

Renvoie : str ("" if the page can be shown)

#### `create_form`

```python
create_form(name: str, title: str)
```

```text
create a card with one field by line: its text on the left, its value on the right
```

Renvoie : ElementGrid

#### `add_field`

```python
add_field(form, name: str, text: str, field)
```

```text
add a field to a form, after its text
```

Renvoie : None

#### `add_text_field`

```python
add_text_field(form, name: str, text: str, value: str, maximumLength: int = 200)
```

```text
add a field where the user writes a text
(a text refused just before comes back: the user corrects it, he does not write everything again)
```

Renvoie : None

#### `add_choice_field`

```python
add_choice_field(form, name: str, text: str, value, choices: dict, method=None)
```

```text
add a field where the user touches a choice
(choices: {value: text shown}, method: called with the value, None if a button saves the form)
```

Renvoie : None

#### `read_written_text`

```python
read_written_text(name: str)
```

```text
read a field of the page shown, and keep its text if it is refused
```

Renvoie : str

#### `forget_written_texts`

```python
forget_written_texts()
```

```text
method used when the texts are accepted, or when another page is shown
```

Renvoie : None

## Shortcut

Fichier : [`classes/interfaces/graphicInterfaces/shortcut.py`](../../../classes/interfaces/graphicInterfaces/shortcut.py) · Hérite de : `MainClass`

```text
shortcut chosen by a user for its task bar: a page, an application, a scenario or an action:

    example:
        Shortcut(shortcutTitle="Musique", shortcutKind="application", shortcutTarget="Musique", shortcutIcon="music", shortcutColor="#ff6b81", shortcutOwner="tetrew")

    the shortcut is only a description: the interface which shows it checks the rights of the user before opening something
```

**Paramètres de création ajoutés par cette classe**

- `shortcutTitle: str = ''`
- `shortcutKind: str = 'page'`
- `shortcutTarget: str = ''`
- `shortcutOwner: str = ''`
- `shortcutIcon: str = ''`
- `shortcutColor: str = ''`
- `shortcutPosition: int = 0`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `shortcutTitle` | oui | text which explains the shortcut (str) |
| `shortcutKind` | oui | what the shortcut opens: page, application, scenario or action (str) |
| `shortcutTarget` | oui | name of the page, of the application or of the action, or uuid of the scenario (str) |
| `shortcutOwner` | oui | name of the user who chose the shortcut: each account has its own ones (str) |
| `shortcutIcon` | oui | name of an icon of senna, or a character (str) |
| `shortcutColor` | oui | color of the square behind the icon (str) |
| `shortcutPosition` | oui | place of the shortcut in the bar, 0 for the first one (int) |

**Méthodes ajoutées par cette classe**

#### `get_hidden_attributes_names` *(statique)*

```python
get_hidden_attributes_names()
```

```text
get the names of the attributes which are never written in an event: the target can be private, for example the path of a file
```

Renvoie : list(str)

#### `is_same`

```python
is_same(shortcut)
```

```text
know if another shortcut opens the same thing for the same user
```

Renvoie : bool

#### `get_icon`

```python
get_icon()
```

```text
get what the task bar draws: the picture of the icon if senna has it, else the first character
```

Renvoie : str

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## GraphicInterface

Fichier : [`classes/interfaces/graphicInterfaces/graphicInterface.py`](../../../classes/interfaces/graphicInterfaces/graphicInterface.py) · Hérite de : `Interface`

```text
graphic interface of a system: a window on the screen of the computer:

    example:
        homeAutomationEngine.graphicInterface = GraphicInterface(interfaceSystemName="homeAutomationEngine", interfaceIsFullScreen=True, readOnly=False)
        homeAutomationEngine.graphicInterface.enable()

    - without interfaceLauncherPath, it is the interface of senna: see GraphicInterfaceApplication, the class of its window
    - a system which has its own window gives its launcher: the interface of senna is then the spare one
    - the parameters are the first choices of the window: what the user changes in the settings is stronger
```

**Paramètres de création ajoutés par cette classe**

- `interfaceIsFullScreen: bool = False`
- `interfaceBarSide: str = 'left'`
- `interfaceBarAlignment: str = 'start'`
- `interfaceLockDelay: int = 300`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `interfaceIsFullScreen` | oui | allow to know if the window takes all the screen (bool) |
| `interfaceBarSide` | oui | side of the window where the task bar is: left or bottom (str) |
| `interfaceBarAlignment` | oui | place of the pages and of the shortcuts in the bar: start (left, or top on the side of the window), center or end (str) |
| `interfaceLockDelay` | oui | duration in seconds without touch before the lock of the session of the user (0: never) (int) |

**Méthodes ajoutées par cette classe**

#### `get_senna_launcher_path` *(statique)*

```python
get_senna_launcher_path()
```

```text
get the file which opens the graphic interface of senna
```

Renvoie : str

#### `get_first_choices`

```python
get_first_choices()
```

```text
get the parameters given to the window
```

Renvoie : dict (names of the choices of GraphicInterfaceApplication, see HOME\_CHOICES)

**Méthodes de ses mères réécrites par cette classe** : `get_launcher_path`, `get_spare_command`, `get_basic_directory`, `prepare_directory`, `update`, `to_dict`, `from_dict`

## PersonPages

Fichier : [`classes/interfaces/graphicInterfaces/personPages.py`](../../../classes/interfaces/graphicInterfaces/personPages.py) · Hérite de : `InterfacePages`

```text
pages of the persons in the graphic interface

    persons: list of the persons, and creation
    person: identity, birth date, contacts, account
    personRelations: family and friends
    personPreferences: all the preferences, also the ones of the mods and of the programs. Each person can change its own ones
    personAuthorizations: what each program can read
    rightsAges: minimum age of each right

    the other pages than personPreferences are only for an administrator, on the computer which keeps the accounts
```

**Méthodes ajoutées par cette classe**

#### `get_user_manager`

```python
get_user_manager()
```

```text
get the class which keeps the accounts and the persons
```

Renvoie : UserManager (None if the accounts are on another computer)

#### `get_person_manager`

```python
get_person_manager()
```

```text
get the class which keeps the persons, with the preferences added by the mods of the interface
```

Renvoie : PersonManager (None if the persons are on another computer)

#### `get_own_person`

```python
get_own_person()
```

```text
get the uuid of the person who uses the interface now
```

Renvoie : str ("" if its account is not linked to a person)

#### `can_change_preferences`

```python
can_change_preferences()
```

```text
know if the connected user can change the preferences of the person shown: its own ones, or all of them for an administrator
```

Renvoie : bool

#### `show_page`

```python
show_page(page: str)
```

```text
show a page of the persons, without the last message and the texts not saved
```

Renvoie : None

#### `show_person`

```python
show_person(personUuid: str, page: str = 'person')
```

```text
show a page of a person
```

Renvoie : None

#### `add_actions`

```python
add_actions(page: str, title: str, backPage: str, saveMethod=None)
```

```text
add the first card of a page: save and come back
```

Renvoie : ElementGrid (a page can add its own buttons)

#### `execute_work`

```python
execute_work(rightIsChecked, method, *values)
```

```text
change a person, an access or an age in a thread, then show the result
(rightIsChecked: method which says if the connected user can do it, called again at the last moment)
```

Renvoie : None

#### `do_work`

```python
do_work(rightIsChecked, method, *values)
```

```text
method used by the thread of execute_work
```

Renvoie : None

#### `refuse_text`

```python
refuse_text(text: str)
```

```text
tell which field is not conform: nothing is saved, and the texts stay in the fields
```

Renvoie : None

#### `get_person_line`

```python
get_person_line(person: Person)
```

```text
get the text of a person in the list: its name, its age and its account
```

Renvoie : str

#### `create_persons_page`

```python
create_persons_page()
```

```text
create the page of all the persons, only for an administrator
```

Renvoie : None

#### `ask_new_person`

```python
ask_new_person()
```

```text
method used by the button which creates a person
```

Renvoie : None

#### `create_new_person`

```python
create_new_person(personName: str)
```

```text
create a person: its page allows to write its informations
```

Renvoie : bool

#### `get_accounts_names`

```python
get_accounts_names()
```

```text
get the accounts which can be linked to the person shown: its own one, and the ones without person
```

Renvoie : list(str)

#### `get_contacts_texts`

```python
get_contacts_texts(person: Person)
```

```text
get the contacts shown: the ones of the core, then the ones added by the programs
```

Renvoie : dict ({name: text})

#### `create_person_page`

```python
create_person_page()
```

```text
create the page of a person: its identity, its contacts, its account
```

Renvoie : None

#### `save_person`

```python
save_person()
```

```text
method used by the button which saves the informations of the person shown
```

Renvoie : None

#### `link_account`

```python
link_account(personUuid: str, userName: str)
```

```text
choose the account of a person, "" for none
```

Renvoie : bool

#### `ask_person_removal`

```python
ask_person_removal()
```

```text
method used by the button which removes a person: the first touch asks a confirmation
```

Renvoie : None

#### `create_relations_page`

```python
create_relations_page()
```

```text
create the page of the family and of the friends of a person: what each other person is for it
```

Renvoie : None

#### `get_groups`

```python
get_groups()
```

```text
get the preferences by group: the groups of the core first, then the ones of the programs
```

Renvoie : dict ({name of the group: list(PersonPreference)})

#### `create_preferences_page`

```python
create_preferences_page()
```

```text
create the page of the preferences of a person: one card for each group
```

Renvoie : None

#### `add_preference_field`

```python
add_preference_field(form, preference: PersonPreference, value)
```

```text
add the field of a preference, which depends on its kind
```

Renvoie : None

#### `save_preferences`

```python
save_preferences()
```

```text
method used by the button which saves the preferences: only the ones which changed are written
```

Renvoie : None

#### `read_preference_field`

```python
read_preference_field(field, preference: PersonPreference)
```

```text
read the value chosen by the user
```

Renvoie : tuple ((bool: False if the text is refused), value (None without preference))

#### `get_access_title`

```python
get_access_title(access: PersonAuthorization)
```

```text
get the text of a program
```

Renvoie : str

#### `get_information_text`

```python
get_information_text(name: str)
```

```text
get the text of an information or of a preference
```

Renvoie : str (the name if it is unknown)

#### `create_accesses_page`

```python
create_accesses_page()
```

```text
create the page where the administrator chooses what each program can read
```

Renvoie : None

#### `get_rights_ages`

```python
get_rights_ages()
```

```text
get the minimum age of each right which can have one
```

Renvoie : dict ({name of the right: int})

#### `create_ages_page`

```python
create_ages_page()
```

```text
create the page where the administrator chooses the minimum age of each right
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `get_page_methods`, `get_page_state`, `get_replacement_page`

## ShortcutManager

Fichier : [`classes/interfaces/graphicInterfaces/shortcutManager.py`](../../../classes/interfaces/graphicInterfaces/shortcutManager.py) · Hérite de : `ElementManager`

```text
class which keeps the shortcuts of the task bar, chosen by each user:

    example:
        manager = ShortcutManager.create_computer_manager(directory)
        manager.add_shortcut(Shortcut(shortcutTitle="Musique", shortcutKind="application", shortcutTarget="Musique", shortcutIcon="music", shortcutOwner="tetrew", readOnly=False))
        manager.get_shortcuts("tetrew")

    the storage is shared: an interface on the screen and another one in a browser show the same shortcuts
```

**Méthodes ajoutées par cette classe**

#### `create_computer_manager` *(statique)*

```python
create_computer_manager(shortcutsDirectory: str)
```

```text
method used by the interfaces for share the shortcuts kept in a folder of this computer
(if they can not be read, nothing is changed: see is_available)
```

Renvoie : ShortcutManager

#### `build_shortcut` *(statique)*

```python
build_shortcut(record: dict)
```

```text
build again a shortcut from what was saved
```

Renvoie : Shortcut (None if the record is damaged)

#### `get_shortcuts`

```python
get_shortcuts(ownerName: str)
```

```text
get the shortcuts of a user, in the order of its bar
```

Renvoie : list(Shortcut) (\[\] if they can not be read, see is\_available)

#### `get_shortcut`

```python
get_shortcut(shortcutUuid: str)
```

```text
get a shortcut
```

Renvoie : Shortcut (None if it is unknown)

#### `find_shortcuts`

```python
find_shortcuts(records: list, ownerName: str)
```

```text
get the shortcuts of a user from the data of the storage, a damaged one is ignored
```

Renvoie : list(Shortcut)

#### `add_shortcut`

```python
add_shortcut(shortcut: Shortcut)
```

```text
add a shortcut at the end of the bar of its user
```

Renvoie : bool (False if it is not conform or locked, if the user already has it, if the bar is full or if it can not be saved)

#### `remove_shortcut`

```python
remove_shortcut(shortcutUuid: str)
```

```text
remove a shortcut from the bar of its user
```

Renvoie : bool (False if it is unknown or if the storage can not be written)

#### `move_shortcuts`

```python
move_shortcuts(ownerName: str, shortcutsUuids: list)
```

```text
change the order of the bar of a user
(shortcutsUuids: all its shortcuts, in their new order)
```

Renvoie : bool (False if the list is not conform or if the storage can not be written)

#### `put_shortcut`

```python
put_shortcut(data: dict, shortcut: Shortcut, answer: dict)
```

```text
method used by add_shortcut for change the data of the storage, without another change at the same time
```

Renvoie : bool (False if nothing must be written: the reason is then in answer)

#### `take_shortcut`

```python
take_shortcut(data: dict, shortcutUuid: str)
```

```text
method used by remove_shortcut for change the data of the storage
```

Renvoie : bool (False if another program has already removed it)

#### `put_order`

```python
put_order(data: dict, ownerName: str, shortcutsUuids: list)
```

```text
method used by move_shortcuts for change the data of the storage
```

Renvoie : bool (False if another program has changed the shortcuts at the same time)

#### `emit_shortcut_event`

```python
emit_shortcut_event(operation: str, shortcut: Shortcut = None, subEvent: str = '')
```

```text
create an event about a shortcut and emit it: it is written in the log and given to on_event
(shortcut: None if it is unknown)
```

Renvoie : bool (False if on\_event failed)

**Méthodes de ses mères réécrites par cette classe** : `get_event_classes`, `get_event_text`

## WebInterface

Fichier : [`classes/interfaces/webInterfaces/webInterface.py`](../../../classes/interfaces/webInterfaces/webInterface.py) · Hérite de : `Interface`

```text
web interface of a system: the graphic interface, shown in the browsers of the house:

    example:
        homeAutomationEngine.webInterface = WebInterface(interfaceSystemName="homeAutomationEngine", interfaceIsOpenToTheHouse=True, readOnly=False)
        homeAutomationEngine.webInterface.set_graphic_interface(homeAutomationEngine.graphicInterface)
        homeAutomationEngine.webInterface.enable()

        print(homeAutomationEngine.webInterface.get_url())

    - each visitor logs in with its account, and has its own window: see WebApplication, the class of the server
    - what the browser shows is the window of the graphic interface itself: a change of its design is never written two times
    - if the graphic interface of the system can not be opened in a browser, the one of senna takes its place, as on the screen
```

**Paramètres de création ajoutés par cette classe**

- `interfacePort: int = 8443`
- `interfaceIsOpenToTheHouse: bool = False`
- `interfaceGraphicDirectory: str = ''`
- `interfaceGraphicLauncherPath: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `interfacePort` | oui | port of the computer where the browsers enter (int) |
| `interfaceIsOpenToTheHouse` | oui | allow to know who can enter: only the computer itself (False), or all the computers and phones of the house, with https (True) (bool) |
| `interfaceGraphicDirectory` | oui | folder of the graphic interface shown in the browsers (empty: the one of senna), see set\_graphic\_interface (str) |
| `interfaceGraphicLauncherPath` | oui | python file which opens the graphic interface shown in the browsers (empty: the one of senna), see set\_graphic\_interface (str) |

**Méthodes ajoutées par cette classe**

#### `get_senna_launcher_path` *(statique)*

```python
get_senna_launcher_path()
```

```text
get the file which opens the web interface of senna
```

Renvoie : str

#### `set_graphic_interface`

```python
set_graphic_interface(graphicInterface: GraphicInterface)
```

```text
show a graphic interface in the browsers: the same window, with the same folder. What changes in it also changes in the browsers
(the graphic interface does not need to be enabled: a computer without screen can only have a web interface)
```

Renvoie : bool (False if the class is locked or if the value is not a GraphicInterface)

#### `get_graphic_directory`

```python
get_graphic_directory()
```

```text
get the folder of the graphic interface shown in the browsers
```

Renvoie : str

#### `get_url`

```python
get_url()
```

```text
get the address to write in a browser
```

Renvoie : str

#### `get_server_choices`

```python
get_server_choices()
```

```text
get the parameters given to the server
```

Renvoie : dict (names read by read\_interface\_choices of the WebApplication)

**Méthodes de ses mères réécrites par cette classe** : `get_launcher_path`, `get_spare_command`, `get_basic_directory`, `prepare_directory`, `update`, `to_dict`, `from_dict`

## GraphicInterfaceApplication

Fichier : [`classes/interfaces/graphicInterfaces/graphicInterfaceApplication.py`](../../../classes/interfaces/graphicInterfaces/graphicInterfaceApplication.py) · Hérite de : `GraphicApplication`

```text
home page of senna, like the one of a phone: applications, widgets, mods and settings

    the user opens it with graphicInterfaceLauncher.py

    pages:
        home: clock, unread notifications, widgets chosen by the user, applications which wait for an authorization
        applications: icons of the applications, a folder dropped on the window is copied in ~/.senna/applications
        application: author, version and state of one application, authorization, start and stop
        notifications, notification: messages of the applications and of the scenarios, for the SuperUser and the Admin
        widgets: choice of the widgets of the first page
        mods: mods of the home page (~/.senna/home/data/mods)
        settings: full screen, side bar, main color
        login: name and password, the other pages are hidden before it
        account: password and logout of the connected user
        users, user: management of the accounts, only for an administrator
        persons, person, personRelations, personPreferences, personAuthorizations, rightsAges: see PersonPages

    rights (see UserRightManager): by default, everybody uses the widgets, a SuperUser starts the applications, an Admin adds and authorizes them

    nothing dropped by the user is executed before his authorization, and each application stays in its own program
    the choices of the user are in data/home.json: they come back at the next start

    for another home page: write a daughter, and write again create_home_page, get_text...
```

**Méthodes ajoutées par cette classe**

#### `launch_home` *(statique)*

```python
launch_home(homeDirectory: str = '')
```

```text
method used by graphicInterfaceLauncher.py for open the home page until its closing
(homeDirectory: "" for the folder .senna/home of the user)
```

Renvoie : int (exit code of the program)

#### `create_home` *(statique)*

```python
create_home(homeDirectory: str)
```

```text
create the home page and its data folder
```

Renvoie : GraphicInterfaceApplication

#### `get_user_path` *(statique)*

```python
get_user_path(name: str)
```

```text
get the path of a folder of senna in the folder of the user
```

Renvoie : str

#### `get_text`

```python
get_text(name: str, *values)
```

```text
get a text shown to the user, a daughter can write it again (example: other language)
(values: put in place of the {} of the text)
```

Renvoie : str

#### `get_date_text`

```python
get_date_text(date: datetime)
```

```text
write a date for the user (example: Mardi 29 décembre)
```

Renvoie : str

#### `get_choices`

```python
get_choices()
```

```text
get the choices of the user, read in the data folder the first time
(a value which is not conform is replaced by the first value)
```

Renvoie : dict (see HOME\_CHOICES)

#### `get_first_choices`

```python
get_first_choices()
```

```text
get the choices before any change of the user: the ones of HOME_CHOICES, with the parameters given by the GraphicInterface of the system
```

Renvoie : dict

#### `set_choice`

```python
set_choice(name: str, value)
```

```text
keep a choice of the user for the next start
```

Renvoie : bool (False if the file can not be written: the choice is kept until the end of the program)

#### `get_choices_path`

```python
get_choices_path()
```

```text
get the file which keeps the choices of the user: each visitor of the network has its own file, the one of the screen never changes
(the name of the file is a fingerprint: a user can choose any character for its name)
```

Renvoie : str

#### `read_choices`

```python
read_choices()
```

```text
read the choices written in the file, a visitor starts with the ones of the screen
```

Renvoie : dict ({} if there is no file, or if it is not conform)

#### `is_in_browser`

```python
is_in_browser()
```

```text
know if this home page is shown to a visitor of the network, not on the screen of the computer
```

Renvoie : bool

#### `ask_server`

```python
ask_server(request: dict)
```

```text
ask something to the server which shows this home page in a browser, see answer_window of the WebServer
```

Renvoie : bool (False if the home page is on the screen, or if the server is ended)

#### `create_monitor`

```python
create_monitor()
```

```text
create the monitor of the applications of the user: it starts them and starts again those which crash
```

Renvoie : ApplicationMonitor

#### `get_applications_directory`

```python
get_applications_directory()
```

```text
get the folder of the applications of the user
```

Renvoie : str

#### `listen_drop`

```python
listen_drop()
```

```text
receive the folders dropped on the window
```

Renvoie : None

#### `show_page`

```python
show_page(name: str)
```

```text
show a page with its last values
```

Renvoie : None

#### `on_page_change`

```python
on_page_change()
```

```text
method called when the page or the side bar changes: the choice of the user is kept
```

Renvoie : None

#### `ask_refresh`

```python
ask_refresh()
```

```text
method used by the buttons and by the threads for show the changes: a button is never removed during its own touch
```

Renvoie : None

#### `get_pages_groups`

```python
get_pages_groups()
```

```text
get the groups of pages written in their own file, a system adds its own ones

    example:
        def get_pages_groups(self):
            if self._pagesGroups is None:
                lightPages = LightPages(readOnly=False)
                lightPages.start(self)
                self._pagesGroups = [*GraphicInterfaceApplication.get_pages_groups(self), lightPages]

            return self._pagesGroups
```

Renvoie : list(InterfacePages)

#### `get_page_group`

```python
get_page_group(page: str)
```

```text
get the group which contains a page
```

Renvoie : InterfacePages (None if it is a page of this class)

#### `refresh_page`

```python
refresh_page(page: str)
```

```text
create again the page shown, if one of its values changed
```

Renvoie : None

#### `get_page_methods`

```python
get_page_methods()
```

```text
get the method which creates each page
```

Renvoie : dict ({name of the page: method})

#### `get_page_state`

```python
get_page_state(page: str)
```

```text
know if a page must be created again: all the values that it shows
```

Renvoie : list

#### `get_person_pages`

```python
get_person_pages()
```

```text
get the pages of the persons, opened by the buttons of the accounts
```

Renvoie : PersonPages

#### `create`

```python
create(className: str, name: str, **values)
```

```text
create an element which can be modified, replaced or not by a mod
```

Renvoie : GraphicElement

#### `create_list`

```python
create_list(name: str, **values)
```

```text
create a card with one element by line: it takes more place if it has a lot of lines
```

Renvoie : ElementGrid

#### `create_button`

```python
create_button(name: str, text: str, method, **values)
```

```text
create a button and choose its method
```

Renvoie : Button

#### `create_switch`

```python
create_switch(name: str, text: str, isOn: bool, method)
```

```text
create a switch and choose its method
```

Renvoie : SwitchButton

#### `create_home_page`

```python
create_home_page()
```

```text
create the first page: the clock, the widgets, then the applications which wait for an authorization
```

Renvoie : None

#### `update_clock`

```python
update_clock()
```

```text
show the time, drawn again only if the text changed
```

Renvoie : None

#### `get_reader_name`

```python
get_reader_name()
```

```text
get the name of the person in front of the screen: each account has its own unread notifications
(without account, everybody shares the same name)
```

Renvoie : str

#### `get_shown_notifications`

```python
get_shown_notifications()
```

```text
get the notifications that this person can see, the newest first: none without the right to see them
```

Renvoie : list(Notification)

#### `get_unread_notifications`

```python
get_unread_notifications()
```

```text
get the notifications that this person has not read, the newest first
```

Renvoie : list(Notification)

#### `update_notifications_count`

```python
update_notifications_count()
```

```text
write the number of unread notifications under their icon in the side bar, visible from all the pages
```

Renvoie : None

#### `get_notification_date`

```python
get_notification_date(notification: Notification)
```

```text
write the date of a notification: the hour, with the day if it is not today
```

Renvoie : str

#### `create_notification_banner`

```python
create_notification_banner(notification: Notification)
```

```text
create the banner of a notification: the color of its level if it is unread, a quiet color after
(a touch shows its complete text)
```

Renvoie : Banner

#### `create_notifications_page`

```python
create_notifications_page()
```

```text
create the page of the notifications, the newest first
```

Renvoie : None

#### `show_notification`

```python
show_notification(notificationUuid: str)
```

```text
show a notification: the person in front of the screen has read it
```

Renvoie : None

#### `create_notification_page`

```python
create_notification_page()
```

```text
create the page of a notification: its complete text, its sender, its date
```

Renvoie : None

#### `get_shown_widgets`

```python
get_shown_widgets()
```

```text
get the widgets of the first page: chosen by the user, and whose application is authorized
```

Renvoie : list of str (names of the applications)

#### `refresh_clients`

```python
refresh_clients()
```

```text
connect the home page to the applications whose widget is shown, and leave the others
```

Renvoie : None

#### `refresh_widgets`

```python
refresh_widgets()
```

```text
method called several times by second for show the last values of the widgets, if they are visible
```

Renvoie : None

#### `touch_waiting_widget`

```python
touch_waiting_widget(card)
```

```text
method called when the user touches the card of a stopped application: it is started
```

Renvoie : None

#### `create_widgets_page`

```python
create_widgets_page()
```

```text
create the page where the user chooses the widgets of the first page
```

Renvoie : None

#### `create_widget_switch`

```python
create_widget_switch(name: str, text: str)
```

```text
create the switch which shows or hides the widget of an application
```

Renvoie : SwitchButton

#### `show_widget`

```python
show_widget(name: str, isShown: bool)
```

```text
add the widget of an application to the first page, or remove it
```

Renvoie : None

#### `get_applications_names`

```python
get_applications_names()
```

```text
get the applications in the order of the alphabet
```

Renvoie : list of str

#### `get_new_applications`

```python
get_new_applications()
```

```text
get the applications that the user must look at: new, or modified
```

Renvoie : list of str

#### `get_application_state`

```python
get_application_state(name: str)
```

```text
get the state of an application at the last check of the monitor
```

Renvoie : str (running, waiting, crashed, stopped or unauthorized: names of texts of HOME\_TEXTS, "" if the application is unknown)

#### `create_applications_page`

```python
create_applications_page()
```

```text
create the page of the icons, with the place where the user drops a folder
```

Renvoie : None

#### `create_application_icon`

```python
create_application_icon(name: str)
```

```text
create the icon of an application: its picture, or the first letter of its name
(a short touch opens it, a long touch shows its informations)
```

Renvoie : IconButton

#### `create_add_button`

```python
create_add_button(name: str)
```

```text
create the button which asks a folder to the user
```

Renvoie : IconButton

#### `create_drop_banner`

```python
create_drop_banner(name: str, title: str)
```

```text
create the place where the user drops a folder: it shows the result of the last one
```

Renvoie : Banner

#### `open_application`

```python
open_application(name: str)
```

```text
method called when the user touches an icon: a stopped application is started, the informations of the others are shown
(in a browser, an authorized application is opened in this browser, even if it is in progress on the computer)
```

Renvoie : None

#### `show_application`

```python
show_application(name: str)
```

```text
show the informations of an application
```

Renvoie : None

#### `create_application_page`

```python
create_application_page()
```

```text
create the page of an application: its author, its state, and what the user can do
```

Renvoie : None

#### `add_texts`

```python
add_texts(card, name: str, texts: list, longText: str, linesCount: int = 6)
```

```text
add lines of text to a card, then a long text cut in short lines
```

Renvoie : None

#### `can_add_folders`

```python
can_add_folders()
```

```text
know if the user can add an application or a mod: an administrator, on the screen of the computer
(a folder of this computer is never shown to a visitor of the network)
```

Renvoie : bool

#### `choose_folder`

```python
choose_folder()
```

```text
ask to the user the folder of an application or of a mod
```

Renvoie : None

#### `import_dropped_folders`

```python
import_dropped_folders(paths: list)
```

```text
method called when the user drops folders on the window: the copy can be long, a thread does it
```

Renvoie : None

#### `import_folders`

```python
import_folders(paths: list)
```

```text
add several folders
```

Renvoie : bool (False if one of them is refused)

#### `import_folder`

```python
import_folder(path: str)
```

```text
copy the folder of an application or of a mod in the folder of the user
(nothing is executed: the user must authorize it after, and an old folder is never replaced)
```

Renvoie : bool (False if the folder is refused, a message tells why)

#### `show_message`

```python
show_message(title: str, text: str, name: str, level: str)
```

```text
tell a result to the user, during HOME_MESSAGE_DURATION
(title, text: names in HOME_TEXTS)
```

Renvoie : None

#### `create_mods_page`

```python
create_mods_page()
```

```text
create the page of the mods of the home page
```

Renvoie : None

#### `authorize_mod`

```python
authorize_mod(name: str, modChecksum: str, isAuthorized: bool)
```

```text
method called when the user touches the switch of a mod: it is enabled at the next start of the home page
```

Renvoie : None

#### `create_settings_page`

```python
create_settings_page()
```

```text
create the page of the settings
```

Renvoie : None

#### `create_colors_card`

```python
create_colors_card()
```

```text
create the card where the administrator chooses the main color
```

Renvoie : Card

#### `set_full_screen`

```python
set_full_screen(isFullScreen: bool)
```

```text
method called when the user changes the size of the window: the choice is kept
```

Renvoie : None

#### `set_side_bar`

```python
set_side_bar(isVisible: bool)
```

```text
method called when the user shows or hides the side bar in the settings
```

Renvoie : None

#### `set_accent_color`

```python
set_accent_color(color: str)
```

```text
change the main color of all the graphic applications: only this value changes in the theme of the user
(the other applications take it at their next start)
```

Renvoie : bool (False if the user has not the right, or if the file of the user is not conform: it is never replaced)

#### `get_pages_rights`

```python
get_pages_rights()
```

```text
know who can see each page: one of the rights is enough, a page which is not in the dict is for everybody
(a system which adds a page writes this method again and adds its rights)
```

Renvoie : dict ({name of the page: list of names of rights})

#### `is_page_allowed`

```python
is_page_allowed(page: str)
```

```text
know if the connected user can see a page
```

Renvoie : bool

#### `update_pages`

```python
update_pages()
```

```text
method called regularly: the bar only shows the pages that the connected user can open
```

Renvoie : None

#### `get_actions_rights`

```python
get_actions_rights()
```

```text
method written again by a system which adds actions in the shortcuts: the right needed by each one
```

Renvoie : dict ({name of the action: name of the right, "" for everybody})

#### `is_shortcut_allowed`

```python
is_shortcut_allowed(shortcut: Shortcut)
```

```text
know if the connected user can use a shortcut: it is hidden when its right is removed, and it comes back with it
```

Renvoie : bool (False if the page or the action does not exist)

#### `is_login_needed`

```python
is_login_needed()
```

```text
know if the login page must hide the others
```

Renvoie : bool

#### `has_house_password`

```python
has_house_password()
```

```text
know if the visitor entered with the password of the house: there are no accounts, see get_user_identifier of the WebApplication
```

Renvoie : bool

#### `execute_with_right`

```python
execute_with_right(rightName: str, method, *values)
```

```text
method used by the buttons for execute in a thread a work which needs a right: checked again, it can have been removed since the creation of the page
```

Renvoie : None

#### `load_session`

```python
load_session()
```

```text
method used at the start for find again the user who wanted to stay connected
```

Renvoie : None

#### `check_user_session`

```python
check_user_session()
```

```text
follow the account of the connected user: closed session, new category...
```

Renvoie : None

#### `receive_checked_session`

```python
receive_checked_session(session: UserSession)
```

```text
method called after each check of the session: a closed one shows the login page, or the locked screen if it is used
(a visitor of the network always comes back to the login page of the server: only the server can give a session to its browser)
```

Renvoie : None

#### `watch_user_session`

```python
watch_user_session()
```

```text
method called regularly: a thread checks the session, the answer can come from another computer
```

Renvoie : None

#### `end_session_check`

```python
end_session_check()
```

```text
method executed by the thread of watch_user_session
```

Renvoie : None

#### `set_user_session`

```python
set_user_session(session: UserSession, stayConnected: bool)
```

```text
show the home page to a user who has just logged in
```

Renvoie : None

#### `forget_session`

```python
forget_session()
```

```text
show the login page: nobody is connected anymore
```

Renvoie : None

#### `show_allowed_page`

```python
show_allowed_page()
```

```text
show the login page if nobody is connected, and leave it after the login
```

Renvoie : None

#### `is_lock_used`

```python
is_lock_used()
```

```text
choose if the window is blurred when the session is locked or expired (False: the login page comes back)
```

Renvoie : bool

#### `change_lock_delay`

```python
change_lock_delay(delay: int)
```

```text
method called when the user chooses after how long the screen is locked: the choice is kept (0: never)
```

Renvoie : bool (False if the user has not the right, or if the value is not conform)

#### `get_field_text`

```python
get_field_text(name: str, isPassword: bool = False)
```

```text
read a field of the page shown, a password is erased from the screen at the same time
```

Renvoie : str

#### `show_account_message`

```python
show_account_message(title: str, text: str, level: str, *values)
```

```text
tell a result on the pages of the accounts: it stays until the next one, a page is never created again while the user writes
```

Renvoie : None

#### `add_account_message`

```python
add_account_message(page: str)
```

```text
add the last result to a page of the accounts
```

Renvoie : None

#### `create_login_page`

```python
create_login_page()
```

```text
create the page which asks the name and the password, or creates the first administrator
```

Renvoie : None

#### `add_first_user`

```python
add_first_user(card: GraphicElement)
```

```text
propose the first account: the user of the computer with its password, or a name and a password chosen for senna
```

Renvoie : None

#### `choose_first_user`

```python
choose_first_user()
```

```text
choose a password for senna, in place of the one of the computer
```

Renvoie : None

#### `ask_system_user`

```python
ask_system_user()
```

```text
method called by the button which creates the first account with the user of the computer
```

Renvoie : None

#### `create_system_user`

```python
create_system_user(password: str)
```

```text
create the first administrator with the user of the computer: the computer checks the password, then senna only keeps its own fingerprint
```

Renvoie : bool

#### `is_first_start`

```python
is_first_start()
```

```text
know if the first administrator must be created, only on the computer which keeps the accounts and on its own screen
```

Renvoie : bool

#### `ask_login`

```python
ask_login()
```

```text
method called by the button of the login page: the check of a password is slow, a thread does it
```

Renvoie : None

#### `login_user`

```python
login_user(userName: str, password: str, stayConnected: bool)
```

```text
login a user on the screen of this computer
```

Renvoie : bool

#### `ask_first_user`

```python
ask_first_user()
```

```text
method called by the button which creates the first administrator
```

Renvoie : None

#### `create_first_user`

```python
create_first_user(userName: str, password: str)
```

```text
create the first administrator, then login
```

Renvoie : bool

#### `check_new_password`

```python
check_new_password(password: str, passwordAgain: str)
```

```text
check a password written two times, a message tells what is wrong
```

Renvoie : bool

#### `execute_account_work`

```python
execute_account_work(method, *values)
```

```text
execute in a thread a work on the accounts, only one at the same time
```

Renvoie : None

#### `get_category_text`

```python
get_category_text(category: str)
```

```text
show a category of users, the one of a mod is shown with its own name
```

Renvoie : str

#### `show_account_page`

```python
show_account_page(page: str)
```

```text
show a page of the accounts, without the last message
```

Renvoie : None

#### `create_account_page`

```python
create_account_page()
```

```text
create the page of the connected user: its password, its logout
```

Renvoie : None

#### `is_manager_shown`

```python
is_manager_shown()
```

```text
know if the accounts can be managed here: by an administrator, on the computer which keeps them
```

Renvoie : bool

#### `logout_user`

```python
logout_user()
```

```text
close the session of the connected user
```

Renvoie : None

#### `ask_password_change`

```python
ask_password_change()
```

```text
method called by the button which changes the password of the connected user
```

Renvoie : None

#### `change_user_password`

```python
change_user_password(oldPassword: str, newPassword: str)
```

```text
change the password of the connected user
```

Renvoie : None

#### `create_pin_card`

```python
create_pin_card()
```

```text
add to the page of the connected user the choice of its PIN code
```

Renvoie : None

#### `ask_pin_change`

```python
ask_pin_change()
```

```text
method called by the button which gives a PIN code to the connected user
```

Renvoie : None

#### `change_user_pin`

```python
change_user_pin(password: str, newPin: str)
```

```text
give a PIN code to the connected user
```

Renvoie : None

#### `remove_user_pin`

```python
remove_user_pin()
```

```text
remove the PIN code of the connected user
```

Renvoie : None

#### `create_users_page`

```python
create_users_page()
```

```text
create the page of all the accounts, only for an administrator
```

Renvoie : None

#### `ask_new_user`

```python
ask_new_user()
```

```text
method called by the button which creates an account
```

Renvoie : None

#### `create_new_user`

```python
create_new_user(userName: str, password: str)
```

```text
create an account: it is Invited, its page allows to change its category
```

Renvoie : None

#### `show_user`

```python
show_user(name: str)
```

```text
show the page of an account
```

Renvoie : None

#### `create_user_page`

```python
create_user_page()
```

```text
create the page of an account: its category, its password, its removal
```

Renvoie : None

#### `create_user_rights_page`

```python
create_user_rights_page()
```

```text
create the page of the rights of an account: one switch for each right, a right different from the one of its category is marked
```

Renvoie : None

#### `change_right`

```python
change_right(rightName: str, isAllowed: bool)
```

```text
method called when the administrator touches the switch of a right
```

Renvoie : None

#### `ask_user_removal`

```python
ask_user_removal()
```

```text
method called by the button which removes an account: the first touch asks a confirmation
```

Renvoie : None

#### `ask_password_reset`

```python
ask_password_reset()
```

```text
method called by the button which gives a new password to an account
```

Renvoie : None

#### `manage_user`

```python
manage_user(action: str, *values)
```

```text
change the account shown
(action: name of the method of UserManager)
```

Renvoie : None

#### `change_user`

```python
change_user(action: str, userName: str, *values)
```

```text
method executed by the thread of manage_user
```

Renvoie : None

#### `execute_in_thread`

```python
execute_in_thread(method, *values)
```

```text
a work which can be long (start, stop, copy): the window continues, and shows the result at the end
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `create_window`, `create_content`, `on_stop`, `refresh`, `create_notification_manager`, `on_visitor_return`, `create_user_identifier`, `get_right_user`, `get_lock_user_name`, `open_new_session`, `receive_unlocked_session`, `forget_locked_user`, `on_unlock`

## InterfaceMonitor

Fichier : [`classes/interfaces/interfaceMonitor.py`](../../../classes/interfaces/interfaceMonitor.py) · Hérite de : `ProcessMonitor`

```text
class which watches the program of an interface, and opens the spare one after too many crashes:

    it is created and used by Interface: a system does not use it directly

    - the interface has its own program: if it crashes, the system continues, and the interface is opened again
    - after too many crashes, the spare interface (the one of senna) takes its place
    - an interface closed by the user stays closed until the next enable
```

**Méthodes ajoutées par cette classe**

#### `set_interface`

```python
set_interface(interface)
```

```text
method used by an interface for receive the events of its program, see receive_process_event of Interface
```

Renvoie : None

#### `set_spare_process`

```python
set_spare_process(process)
```

```text
choose the program opened after too many crashes of the interface
```

Renvoie : bool (False if the value is not a process, None: nothing is opened)

#### `get_interface_process_name`

```python
get_interface_process_name()
```

```text
get the name of the program watched now: the interface, or the spare one
```

Renvoie : str (None if nothing is watched)

#### `forget_processes`

```python
forget_processes()
```

```text
stop watching the interface and the spare one
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `launch_process`, `on_event`
