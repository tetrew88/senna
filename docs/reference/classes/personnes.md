# Référence : Personnes

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`Person`](#person) · [`PersonAuthorization`](#personauthorization) · [`PersonPreference`](#personpreference) · [`PersonElementManager`](#personelementmanager) · [`PersonTool`](#persontool) · [`PersonAuthorizationManager`](#personauthorizationmanager) · [`PersonManager`](#personmanager) · [`PersonPreferenceManager`](#personpreferencemanager)

## Person

Fichier : [`classes/persons/person.py`](../../../classes/persons/person.py) · Hérite de : `MainClass`

```text
class which describes somebody: an inhabitant, a member of the family, a guest...

    a person is not an account: a baby or a guest can exist here without login
        the account of somebody is linked to its person with userPersonUuid of User

    everything is optional, except the shown name: an information which is not known is empty
    the age is never saved: it is calculated with the birth date, it is always exact

    a program or a mod adds its own informations in the preferences: see PersonPreference

    security:
        only the shown name and the status are in the events, in the errors and in the log: everything else is private
        the persons are saved in an encrypted file, and a program of a user reads only what the administrator allows: see PersonManager

    example:
        person = Person(personName="Léa", personBirthDate="2019-03-08", readOnly=False)
        person.personAge                          -> 7
        person.personAgeGroup                     -> "child"
        person.set_preference("wakeUpTime", "07:30")
```

**Paramètres de création ajoutés par cette classe**

- `personName: str = ''`
- `personStatus: str = 'resident'`
- `personFirstName: str = ''`
- `personLastName: str = ''`
- `personBirthDate: str = ''`
- `personPicturePath: str = ''`
- `personLanguage: str = ''`
- `personContacts: dict = None`
- `personRelations: dict = None`
- `personPreferences: dict = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `personName` | oui | name shown, a person without name can not be saved (str) |
| `personStatus` | oui | link with the house: resident, relative or guest (str) |
| `personFirstName` | oui | first name (str) |
| `personLastName` | oui | last name (str) |
| `personBirthDate` | oui | day of birth, like 2019-03-08 (str) |
| `personPicturePath` | oui | path of the file of the picture on the computer which keeps the persons (str) |
| `personLanguage` | oui | language spoken, like fr or fr-FR (str) |
| `personContacts` | oui | contacts: {phone, email, address, emergency...: text} (dict) |
| `personRelations` | oui | family and friends: {uuid of another person: what it is for this person} (dict) |
| `personPreferences` | oui | tastes and habits: {name of the preference: value} (dict) |
| `personAge` | non | number of years, -1 if the birth date is not known (int) |
| `personAgeGroup` | non | child, teenager or adult, "" if the age is not known (str) |

**Méthodes ajoutées par cette classe**

#### `find_age_group` *(statique)*

```python
find_age_group(age: int)
```

```text
get the group of an age, see PERSON_AGE_GROUPS of globalValues
(also used with the age written in a UserSession)
```

Renvoie : str (child, teenager or adult, "" if the age is not known)

#### `get_hidden_attributes_names` *(statique)*

```python
get_hidden_attributes_names()
```

```text
get the names of the attributes which are never written in an event: only the shown name and the status are
(written again by a daughter or a mod which has another private information)
```

Renvoie : list(str)

#### `is_old_enough`

```python
is_old_enough(minimumAge: int)
```

```text
know if the person has at least an age (example: a film)
```

Renvoie : bool (False if its birth date is not known)

#### `get_information`

```python
get_information(informationName: str)
```

```text
read an information or a preference with its name: see PERSON_INFORMATIONS of globalValues
(a program of a user must use read_information of PersonManager, which checks its access)

    example:
        person.get_information("age")
        person.get_information("dayTemperature")
```

Renvoie : value of the information (None if it is not known)

#### `set_preference`

```python
set_preference(preferenceName: str, value)
```

```text
write a preference, None for erase it
(see set_preference of PersonManager for check it with its PersonPreference and save it)
```

Renvoie : bool (False if the class is locked or if a value is not conform)

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## PersonAuthorization

Fichier : [`classes/persons/personAuthorization.py`](../../../classes/persons/personAuthorization.py) · Hérite de : `MainClass`

```text
class which describes what a program can read about the persons: an application, a mod or another system

    everything is refused before the choice of the administrator: see PersonAuthorizationManager, which keeps and checks the accesses

    example:
        access = PersonAuthorization(personAuthorizationReader="meteo", personAuthorizationKind="application", personAuthorizationAllowedInformations=["language"])
        access.get_state("language")       -> "allowed"
        access.get_state("age")            -> "refused"
```

**Paramètres de création ajoutés par cette classe**

- `personAuthorizationReader: str = ''`
- `personAuthorizationKind: str = 'application'`
- `personAuthorizationAllowedInformations: list = None`
- `personAuthorizationAskedInformations: list = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `personAuthorizationReader` | oui | name of the program which reads (str) |
| `personAuthorizationKind` | oui | kind of program: application, mod or system (str) |
| `personAuthorizationAllowedInformations` | oui | informations and preferences that the program can read (list) |
| `personAuthorizationAskedInformations` | oui | informations and preferences that the program asks, without answer of the administrator (list) |

**Méthodes ajoutées par cette classe**

#### `get_access_name` *(statique)*

```python
get_access_name(kind: str, readerName: str)
```

```text
get the name which identifies a program: an application and a mod can have the same name

    example:
        PersonAuthorization.get_access_name("application", "meteo")     # application:meteo
```

Renvoie : str

#### `get_state`

```python
get_state(informationName: str)
```

```text
know what the program can do with an information
```

Renvoie : str (allowed, asked, or refused)

#### `set_state`

```python
set_state(informationName: str, state: str)
```

```text
change what the program can do with an information
(see set_access of PersonAuthorizationManager for save it)
```

Renvoie : bool (False if the class is locked or if a value is not conform)

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## PersonPreference

Fichier : [`classes/persons/personPreference.py`](../../../classes/persons/personPreference.py) · Hérite de : `MainClass`

```text
class which describes a preference that the persons can have: wanted temperature, favorite music...

    it does not contain the choice of somebody: this one is in personPreferences of Person

    the preferences of the core are in PERSON_PREFERENCES of globalValues, PersonPreferenceManager knows them all

    an application or a system adds its own preference with add_preference of PersonPreferenceManager
    a mod adds its own one: a daughter of this class, which only changes the basic values of its __init__, registered in the ClassRegistry
    it is then shown to the user with the others, in the interface

    example:
        preference = PersonPreference(personPreferenceName="meteo.city", personPreferenceText="Ville", personPreferenceGroup="Météo", personPreferenceKind="text")
        preference.check_value("Lyon")
```

**Paramètres de création ajoutés par cette classe**

- `personPreferenceName: str = ''`
- `personPreferenceText: str = ''`
- `personPreferenceGroup: str = ''`
- `personPreferenceKind: str = 'text'`
- `personPreferenceChoices: dict = None`
- `personPreferenceMinimum: float = None`
- `personPreferenceMaximum: float = None`
- `personPreferenceUnit: str = ''`
- `personPreferenceOwner: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `personPreferenceName` | oui | name of the preference, a program writes its own name before: meteo.city (str) |
| `personPreferenceText` | oui | text shown to the user (str) |
| `personPreferenceGroup` | oui | group in the interface: one of PERSON\_PREFERENCE\_GROUPS, or another text (str) |
| `personPreferenceKind` | oui | kind of the value: boolean, number, text, texts, time, choice, choices (str) |
| `personPreferenceChoices` | oui | choices of the kinds choice and choices: {value: text shown} (dict) |
| `personPreferenceMinimum` | oui | smallest number accepted, None without limit (float) |
| `personPreferenceMaximum` | oui | biggest number accepted, None without limit (float) |
| `personPreferenceUnit` | oui | unit of the number: %, °C... (str) |
| `personPreferenceOwner` | oui | program which added it, it can always read it: see get\_access\_name of PersonAuthorization, "" for the core (str) |

**Méthodes ajoutées par cette classe**

#### `check_value`

```python
check_value(value)
```

```text
check if a person can have a value for this preference

    example:
        preference.check_value(20.5)
```

Renvoie : bool

#### `check_number`

```python
check_number(value)
```

```text
method used by check_value for check a number with the minimum and the maximum
(python accepts True as the number 1: it is refused here)
```

Renvoie : bool

#### `check_time`

```python
check_time(value)
```

```text
method used by check_value for check an hour written like 07:30
```

Renvoie : bool

#### `read_text`

```python
read_text(text: str)
```

```text
method used by an interface for change the text written by the user into a value of this preference
(several texts are separated by commas, 20,5 and 20.5 are the same number, 7:30 and 07:30 the same hour)
```

Renvoie : value of the preference (None if the text is not conform)

#### `write_text`

```python
write_text(value)
```

```text
method used by an interface for write a value in a field: the opposite of read_text
```

Renvoie : str ("" if there is no value)

#### `get_shown_text`

```python
get_shown_text()
```

```text
get the text shown to the user, with its unit
```

Renvoie : str (the name if it has no text)

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## PersonElementManager

Fichier : [`classes/persons/personElementManager.py`](../../../classes/persons/personElementManager.py) · Hérite de : `ElementManager`

```text
mother of the managers of the persons, of their preferences and of the accesses of the programs

    it reads the elements of a storage shared by several programs, and creates the events
    a daughter gives the class of its elements with get_element_class
```

**Méthodes ajoutées par cette classe**

#### `get_element_class`

```python
get_element_class()
```

```text
method written again by the daughters: class of the elements kept by the manager
```

Renvoie : type

#### `get_element_key`

```python
get_element_key(element)
```

```text
get the name which identifies an element in the storage: its uuid, a daughter can choose another value
```

Renvoie : str

#### `read_instances`

```python
read_instances()
```

```text
read the elements, also the ones written by the other programs
(the storage is only read again if it changed: it can be called often. Never give these instances: see get_elements)
```

Renvoie : dict ({key: element}) ({} if they can not be read, see is\_available)

#### `get_elements`

```python
get_elements()
```

```text
get a copy of all the elements, in the order of their creation
```

Renvoie : list

#### `get_element`

```python
get_element(elementKey: str)
```

```text
get a copy of an element
```

Renvoie : element (None if it is unknown)

#### `copy_element`

```python
copy_element(element)
```

```text
copy an element, with its uuid (clone gives another one): the copy can be modified
```

Renvoie : element

#### `put_record`

```python
put_record(data: dict, element, lastRecord: dict = None)
```

```text
method used in a method given to change_data of the storage: it adds an element, or replaces the one with the same key
```

Renvoie : bool (False if the element is not conform: nothing must be written)

#### `find_record`

```python
find_record(data: dict, elementKey: str)
```

```text
method used in a method given to change_data of the storage: it gives the record of an element
```

Renvoie : dict (None if it is unknown)

#### `emit_element_event`

```python
emit_element_event(operation: str, element=None, subEvent: str = '', **values)
```

```text
create an event about an element and emit it: it is written in the log and given to on_event
    - element: None if it is unknown
    - values: attributes which only exist in this event, for example changedPersonInformation
```

Renvoie : bool (False if on\_event failed)

**Méthodes de ses mères réécrites par cette classe** : `get_event_text`

## PersonTool

Fichier : [`classes/tools/personTools/personTool.py`](../../../classes/tools/personTools/personTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functinality of a person tool

    (it saves and loads the persons, their preferences and the accesses of the programs, and reads the dates: it keeps nothing, see PersonManager)

    example:
        record = PersonTool.get_record(person)                     # dict to save
        person = PersonTool.build_instance(record, Person)         # the same person
        PersonTool.read_date("8/3/2019")                           # 2019-03-08
```

**Méthodes ajoutées par cette classe**

#### `get_class` *(statique)*

```python
get_class(className: str, motherClass: type)
```

```text
get a class from its name: the mother, or one of its daughters
(a daughter written by a mod is found as soon as the mod is loaded)
```

Renvoie : class (None if the name is unknown)

#### `get_record` *(statique)*

```python
get_record(instance, motherClass: type = <class 'Person'>, recordUuid: str = '', lastRecord: dict = None)
```

```text
get the dict to save for a person, a preference or an access: its data and the names of its classes
    - recordUuid: name which identifies the record, "" for the uuid of the instance
    - lastRecord: record from which it was built. If its class was unknown (mod of another program), its name and its own informations are kept
    - the data is private: the record must be saved in an encrypted file
```

Renvoie : dict ({} if it is not conform)

#### `build_instance` *(statique)*

```python
build_instance(record: dict, motherClass: type = <class 'Person'>)
```

```text
build again an instance from its record, with the first of its classes which is known
(the class of a mod of another program is replaced by its mother)
```

Renvoie : instance of motherClass (None if the record is damaged)

#### `read_date` *(statique)*

```python
read_date(text: str)
```

```text
change a date written by the user into a date like 2019-03-08
(accepted: 8/3/2019, 08.03.2019, 08-03-2019 and 2019-03-08. The year has always 4 figures: nobody has to guess its century)
```

Renvoie : str ("" if it is not a date)

#### `get_date_text` *(statique)*

```python
get_date_text(isoDate: str)
```

```text
write a date for the user, like 08/03/2019
```

Renvoie : str ("" if the date is not conform)

#### `sort_persons` *(statique)*

```python
sort_persons(persons: list)
```

```text
sort persons in the order of the alphabet, for show them (the other values are ignored)
```

Renvoie : list(Person)

## PersonAuthorizationManager

Fichier : [`classes/persons/personAuthorizationManager.py`](../../../classes/persons/personAuthorizationManager.py) · Hérite de : `PersonElementManager`

```text
class which knows what each program can read about the persons: applications, mods, other systems

    everything is refused before the choice of the administrator
    a program which reads something without access does not receive it, and the administrator sees what it asked

    limit: it protects the informations from a program which uses the methods of senna
        an application has the same rights as the user of the computer: a malicious one could open the files itself
        only authorize the applications and the mods whose origin is known

    example:
        manager.check_access(PERSON_AUTHORIZATION_KIND_APPLICATION, "meteo", "language")              -> False: the access is asked
        manager.set_access(PERSON_AUTHORIZATION_KIND_APPLICATION, "meteo", "language", True)          # choice of the administrator
        manager.check_access(PERSON_AUTHORIZATION_KIND_APPLICATION, "meteo", "language")              -> True
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `accessesCount` | non | number of programs which have asked something (int) |

**Méthodes ajoutées par cette classe**

#### `create_computer_manager` *(statique)*

```python
create_computer_manager(usersDirectory: str)
```

```text
method used by the class which manages the accounts of a folder: the choices of the administrator are kept in the same folder, in an encrypted file
(if they can not be read, nothing is given: see is_available)
```

Renvoie : PersonAuthorizationManager

#### `get_accesses`

```python
get_accesses()
```

```text
get the accesses of all the programs which have asked something
```

Renvoie : list(PersonAuthorization)

#### `get_access`

```python
get_access(kind: str, readerName: str)
```

```text
get the access of a program
```

Renvoie : PersonAuthorization (None if it never asked anything)

#### `is_allowed`

```python
is_allowed(kind: str, readerName: str, informationName: str)
```

```text
know if a program can read an information or a preference, without event
```

Renvoie : bool (False if the administrator has not chosen)

#### `check_access`

```python
check_access(kind: str, readerName: str, informationName: str, personName: str = '')
```

```text
method used when a program reads an information: a refusal gives an event, and the administrator sees what the program asks
(the event is only given the first time: a program can ask again every second)
```

Renvoie : bool

#### `ask_access`

```python
ask_access(kind: str, readerName: str, informationsNames: list)
```

```text
method used by a program for ask to read informations: the administrator chooses in the interface

    example:
        manager.ask_access(PERSON_AUTHORIZATION_KIND_APPLICATION, "meteo", ["language", "wakeUpTime"])
```

Renvoie : bool (False if a value is not conform or if it can not be saved)

#### `set_access`

```python
set_access(kind: str, readerName: str, informationName: str, isAllowed: bool)
```

```text
method used by the administrator for allow or refuse an information to a program
(the interface must check before that the user is an administrator)
```

Renvoie : bool (False if a value is not conform or if it can not be saved)

#### `remove_access`

```python
remove_access(kind: str, readerName: str)
```

```text
forget a program: it must ask again
```

Renvoie : bool (False if it is unknown or if the storage can not be written)

#### `change_access`

```python
change_access(kind: str, readerName: str, informationName: str, state: str)
```

```text
method used by ask_access and set_access for change what a program can read, and save it
```

Renvoie : bool

#### `put_access`

```python
put_access(data: dict, kind: str, readerName: str, informationName: str, state: str, answer: dict)
```

```text
method used by change_access for change the data of the storage, without another change at the same time
```

Renvoie : bool (False if nothing must be written)

**Méthodes de ses mères réécrites par cette classe** : `get_element_class`, `get_element_key`, `get_event_classes`

## PersonManager

Fichier : [`classes/persons/personManager.py`](../../../classes/persons/personManager.py) · Hérite de : `PersonElementManager`

```text
class which keeps the persons: their informations, their family, their preferences

    a person can have an account, see set_user_person of UserManager, but it is not needed

    the methods which change a person do not check who calls them: the interface must check it with check_right and USER_RIGHT_MANAGE_USERS
    (UserManager gives to a connected user what it can do with its own person: see set_person_preference)

    the applications, the mods and the other systems never receive a Person: they use read_information, which checks their access

    security:
        the persons are in an encrypted file, in the folder of the accounts
        the values are never in the log, in an event or in an error: only the shown name, the status, and the names of the changed informations

    example:
        manager = PersonManager.create_computer_manager(usersDirectory)
        lea = manager.create_person("Léa", personBirthDate="2019-03-08")
        manager.get_person(lea.uuid).personAge                       -> 7
        manager.set_preference(lea.uuid, "dayTemperature", 20.5)
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `personsCount` | non | number of persons (int) |

**Méthodes ajoutées par cette classe**

#### `create_computer_manager` *(statique)*

```python
create_computer_manager(usersDirectory: str)
```

```text
method used by the class which manages the accounts of a folder: the persons are kept in the same folder, in an encrypted file
(if they can not be read, nothing is given: see is_available)
```

Renvoie : PersonManager

#### `get_preference_manager`

```python
get_preference_manager()
```

```text
get the class which knows the preferences that the persons can have
```

Renvoie : PersonPreferenceManager

#### `set_preference_manager`

```python
set_preference_manager(preferenceManager: PersonPreferenceManager)
```

```text
choose the class which knows the preferences
```

Renvoie : bool

#### `get_access_manager`

```python
get_access_manager()
```

```text
get the class which knows what each program can read
```

Renvoie : PersonAuthorizationManager

#### `set_access_manager`

```python
set_access_manager(accessManager: PersonAuthorizationManager)
```

```text
choose the class which knows what each program can read
```

Renvoie : bool

#### `get_persons`

```python
get_persons()
```

```text
get a copy of all the persons, in the order of the alphabet
```

Renvoie : list(Person) (\[\] if they can not be read, see is\_available)

#### `get_person`

```python
get_person(personUuid: str)
```

```text
get a copy of a person
```

Renvoie : Person (None if it is unknown)

#### `get_person_age`

```python
get_person_age(personUuid: str)
```

```text
get the age of a person, without copy: it can be called often
```

Renvoie : int (-1 if the person or its birth date is not known)

#### `create_person`

```python
create_person(personName: str, **values)
```

```text
create a person and save it
(values: other attributes of Person)

    example:
        manager.create_person("Léa", personBirthDate="2019-03-08")
```

Renvoie : Person (None if a value is not conform, if the name is already used, or if it can not be saved)

#### `add_person`

```python
add_person(person: Person)
```

```text
save a new person
```

Renvoie : bool (False if it is not conform, if its name is already used, or if it can not be saved)

#### `update_person`

```python
update_person(personUuid: str, values: dict)
```

```text
change informations of a person: one event for each one, without its value
(values: names of the attributes of Person. If one value is refused, nothing changes)

    example:
        manager.update_person(lea.uuid, {"personBirthDate": "2019-03-08", "personLanguage": "fr"})
```

Renvoie : bool (False if the person is unknown, if a value is not conform, or if it can not be saved)

#### `remove_person`

```python
remove_person(personUuid: str)
```

```text
remove a person, also from the relations of the others
(its account stays: it is only not linked anymore)
```

Renvoie : bool (False if it is unknown or if the storage can not be written)

#### `set_relation`

```python
set_relation(personUuid: str, otherUuid: str, relation: str)
```

```text
write what a person is for another one: the opposite is written for the other one at the same time
(relation: one of PERSON_RELATIONS, "" for erase it)

    example:
        manager.set_relation(lea.uuid, paul.uuid, "parent")     # Paul is a parent of Léa, Léa is a child of Paul
```

Renvoie : bool (False if a person is unknown, if the relation is not conform, or if it can not be saved)

#### `set_preference`

```python
set_preference(personUuid: str, preferenceName: str, value)
```

```text
write a preference of a person, None for erase it

    example:
        manager.set_preference(lea.uuid, "wakeUpTime", "07:30")
```

Renvoie : bool (False if the person or the preference is unknown, if the value is not conform, or if it can not be saved)

#### `check_preferences`

```python
check_preferences(preferences: dict)
```

```text
check values with the preferences known by the manager
```

Renvoie : bool

#### `is_information_known`

```python
is_information_known(informationName: str)
```

```text
know if an information or a preference exists
```

Renvoie : bool

#### `read_information`

```python
read_information(kind: str, readerName: str, personUuid: str, informationName: str)
```

```text
method used when an application, a mod or another system reads an information or a preference: its access is checked
(a program always reads the preferences that it added itself)

    example:
        manager.read_information(PERSON_AUTHORIZATION_KIND_MOD, "ambiance", lea.uuid, "lightColor")
```

Renvoie : value of the information (None if it is not known, or if the access is refused)

#### `write_preference`

```python
write_preference(kind: str, readerName: str, personUuid: str, preferenceName: str, value)
```

```text
method used when an application, a mod or another system writes a preference: it can only change the ones that it added itself
```

Renvoie : bool

#### `is_owner`

```python
is_owner(kind: str, readerName: str, preferenceName: str)
```

```text
know if a program added a preference
```

Renvoie : bool

#### `is_born`

```python
is_born(birthDate: str)
```

```text
check that a birth date is not in the future
```

Renvoie : bool (True without date)

#### `is_name_used`

```python
is_name_used(data: dict, personName: str, personUuid: str)
```

```text
know if another person has the same name: the users could not know who is who
(upper and lower case are the same)
```

Renvoie : bool

#### `put_person`

```python
put_person(data: dict, person: Person, answer: dict)
```

```text
method used by add_person for change the data of the storage, without another change at the same time
```

Renvoie : bool (False if nothing must be written)

#### `change_person`

```python
change_person(data: dict, personUuid: str, values: dict, answer: dict)
```

```text
method used by update_person for change the data of the storage, without another change at the same time
```

Renvoie : bool (False if nothing must be written)

#### `change_values`

```python
change_values(data: dict, person: Person, values: dict)
```

```text
method used by change_person for write the new values in the person, with all the checks
```

Renvoie : str (problem, "" if all the values are accepted)

#### `get_changes`

```python
get_changes(lastPerson: Person, person: Person)
```

```text
method used by change_person for know what changed, without the values
```

Renvoie : dict ({name of the information: defined or erased})

#### `change_relations`

```python
change_relations(data: dict, personUuid: str, otherUuid: str, relation: str)
```

```text
method used by set_relation for change the two persons with only one writing
```

Renvoie : bool (False if nothing must be written)

#### `take_person`

```python
take_person(data: dict, personUuid: str)
```

```text
method used by remove_person for change the data of the storage, without another change at the same time
```

Renvoie : bool (False if nothing must be written: another program has already removed it)

**Méthodes de ses mères réécrites par cette classe** : `get_element_class`, `get_event_classes`

## PersonPreferenceManager

Fichier : [`classes/persons/personPreferenceManager.py`](../../../classes/persons/personPreferenceManager.py) · Hérite de : `PersonElementManager`

```text
class which knows all the preferences that the persons can have

    it does not contain the choices of the persons: see PersonManager

    three origins:
        the core: PERSON_PREFERENCES of globalValues
        the mods: daughters of PersonPreference, see set_class_registry
        the applications and the systems: add_preference, they are saved and the other programs know them
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `preferencesCount` | non | number of preferences (int) |

**Méthodes ajoutées par cette classe**

#### `create_computer_manager` *(statique)*

```python
create_computer_manager(usersDirectory: str)
```

```text
method used by the class which manages the accounts of a folder: the preferences of the programs are kept in the same folder, in an encrypted file
(if they can not be read, nothing is given: see is_available)
```

Renvoie : PersonPreferenceManager

#### `create_core_preferences` *(statique)*

```python
create_core_preferences()
```

```text
create the preferences of the core, see PERSON_PREFERENCES of globalValues
```

Renvoie : dict ({name: PersonPreference})

#### `set_class_registry`

```python
set_class_registry(registry: ClassRegistry)
```

```text
give the registry of the mods, if one of them adds a preference
```

Renvoie : bool

#### `get_mods_preferences`

```python
get_mods_preferences()
```

```text
get the preferences added by the mods: daughters of PersonPreference written in the registry
```

Renvoie : dict ({name: PersonPreference})

#### `get_preferences`

```python
get_preferences()
```

```text
get all the preferences: the ones of the core, of the mods, then of the programs
(two preferences with the same name: the first one is kept, nobody replaces a preference of the core)
```

Renvoie : list(PersonPreference)

#### `get_preference`

```python
get_preference(preferenceName: str)
```

```text
get a preference
```

Renvoie : PersonPreference (None if it is unknown)

#### `add_preference`

```python
add_preference(preference: PersonPreference)
```

```text
method used by a program for add its own preference: the interface shows it to the users with the others
(it is saved: a program can call this method at each start, its last version replaces the old one)

    example:
        manager.add_preference(PersonPreference(personPreferenceName="meteo.city", personPreferenceText="Ville", personPreferenceOwner="application:meteo"))
```

Renvoie : bool (False if it is not conform, if its name is used by another program, or if it can not be saved)

#### `remove_preference`

```python
remove_preference(preferenceName: str)
```

```text
remove a preference added by a program: the choices of the persons stay in their informations
```

Renvoie : bool (False if it is unknown, or if it is one of the core or of a mod)

#### `put_preference`

```python
put_preference(data: dict, preference: PersonPreference, answer: dict)
```

```text
method used by add_preference for change the data of the storage, without another change at the same time
```

Renvoie : bool (False if nothing must be written)

#### `is_same`

```python
is_same(firstPreference: PersonPreference, secondPreference: PersonPreference)
```

```text
method used by put_preference for know if two preferences ask the same thing
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `get_element_class`, `get_element_key`, `get_event_classes`
