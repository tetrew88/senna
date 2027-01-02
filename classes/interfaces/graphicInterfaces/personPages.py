"""core imports"""
from globalValues import HOME_LINE_HEIGHT
from globalValues import HOME_MINIMUM_LINE_HEIGHT
from globalValues import MAX_PERSON_LONG_TEXT_LENGTH
from globalValues import MAX_PERSON_NAME_LENGTH
from globalValues import MAX_PERSON_TEXT_LENGTH
from globalValues import PERSON_AUTHORIZATION_KINDS
from globalValues import PERSON_CONTACTS
from globalValues import PERSON_INFORMATIONS
from globalValues import PERSON_INFORMATION_BIRTH_DATE
from globalValues import PERSON_PREFERENCE_GROUPS
from globalValues import PERSON_PREFERENCE_KIND_BOOLEAN
from globalValues import PERSON_PREFERENCE_KIND_CHOICE
from globalValues import PERSON_PREFERENCE_KIND_CHOICES
from globalValues import PERSON_RELATIONS
from globalValues import PERSON_STATUSES
from globalValues import UNKNOWN_AGE
from globalValues import USER_RIGHTS_AGES
from classes.interfaces.graphicInterfaces.interfacePages import *
from classes.persons.person import Person
from classes.persons.personAuthorization import PersonAuthorization
from classes.persons.personPreference import PersonPreference
from classes.tools.personTools.personTool import PersonTool
from classes.users.userIdentifiers.userManager import UserManager

"""basic values"""
BASIC_DESCRIPTION = "instance of person pages"
BASIC_CLASS_DESCRIPTION = "pages of the persons in the graphic interface: identity, family, preferences, accesses of the programs, ages of the rights"

class PersonPages(InterfacePages):
    """
        pages of the persons in the graphic interface

            persons: list of the persons, and creation
            person: identity, birth date, contacts, account
            personRelations: family and friends
            personPreferences: all the preferences, also the ones of the mods and of the programs. Each person can change its own ones
            personAuthorizations: what each program can read
            rightsAges: minimum age of each right

            the other pages than personPreferences are only for an administrator, on the computer which keeps the accounts

            heritage:
                MainClass
                InterfacePages

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int (0: default, 1: low, 2: medium, 3: high)
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int (in seconds, 0: immortal)
                priority: int (0: default, 1: low, 2: medium, 3: high)

            properties:
                readOnly: allow to know if the class is locked, a locked class can not be modified (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: unique identifier of the element, created automatically (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: duration of validity of the element in seconds, counted since the last modification (int (0: immortal))
                    instantiationDatetime: datetime of the creation of the class, in UTC (datetime) (readonly)
                    strInstantiationDatetime: text in the local time of the computer (str) (readonly)
                    instantiationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                    update informations:
                        instanceVersion: version of the instance, increased by 1 at each modification (int)
                        lastModificationDatetime: datetime of the last modification of the class, in UTC (datetime)
                        strLastModificationDatetime: text in the local time of the computer (str) (readonly)
                        lastModificationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default, 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: PersonPages)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: PersonPages)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: PersonPages)

                persons methods:
                    get_user_manager: method used for get the class which keeps the accounts and the persons (return: UserManager (None if the accounts are on another computer))
                    get_person_manager: method used for get the class which keeps the persons, with the preferences added by the mods of the interface (return: PersonManager (None if the persons are on another computer))
                    get_own_person: method used for get the uuid of the person who uses the interface now (return: str ("" if its account is not linked to a person))
                    can_change_preferences: method used for know if the connected user can change the preferences of the person shown: its own ones, or all of them for an administrator (return: bool)

                pages methods:
                    get_page_methods: method used for get the method which creates each page (return: dict ({name of the page: method}))
                    get_page_state: method used for know if a page must be created again: all the values that it shows (return: list)
                    get_replacement_page: method used for know which page must be shown in place of this one: the person was removed, or the accounts are on another computer (return: str ("" if the page can be shown))
                    show_page: method used for show a page of the persons, without the last message and the texts not saved (return: None)
                    show_person: method used for show a page of a person (return: None)
                    add_actions: method used for add the first card of a page: save and come back (return: ElementGrid (a page can add its own buttons))
                    execute_work: method used for change a person, an access or an age in a thread, then show the result (return: None)
                    do_work: method used by the thread of execute_work (return: None)
                    refuse_text: method used for tell which field is not conform: nothing is saved, and the texts stay in the fields (return: None)

                persons list methods:
                    get_person_line: method used for get the text of a person in the list: its name, its age and its account (return: str)
                    create_persons_page: method used for create the page of all the persons, only for an administrator (return: None)
                    ask_new_person: method used by the button which creates a person (return: None)
                    create_new_person: method used for create a person: its page allows to write its informations (return: bool)

                person page methods:
                    get_accounts_names: method used for get the accounts which can be linked to the person shown: its own one, and the ones without person (return: list(str))
                    get_contacts_texts: method used for get the contacts shown: the ones of the core, then the ones added by the programs (return: dict ({name: text}))
                    create_person_page: method used for create the page of a person: its identity, its contacts, its account (return: None)
                    save_person: method used by the button which saves the informations of the person shown (return: None)
                    link_account: method used for choose the account of a person, "" for none (return: bool)
                    ask_person_removal: method used by the button which removes a person: the first touch asks a confirmation (return: None)

                relations page methods:
                    create_relations_page: method used for create the page of the family and of the friends of a person: what each other person is for it (return: None)

                preferences page methods:
                    get_groups: method used for get the preferences by group: the groups of the core first, then the ones of the programs (return: dict ({name of the group: list(PersonPreference)}))
                    create_preferences_page: method used for create the page of the preferences of a person: one card for each group (return: None)
                    add_preference_field: method used for add the field of a preference, which depends on its kind (return: None)
                    save_preferences: method used by the button which saves the preferences: only the ones which changed are written (return: None)
                    read_preference_field: method used for read the value chosen by the user (return: tuple ((bool: False if the text is refused), value (None without preference)))

                accesses page methods:
                    get_access_title: method used for get the text of a program (return: str)
                    get_information_text: method used for get the text of an information or of a preference (return: str (the name if it is unknown))
                    create_accesses_page: method used for create the page where the administrator chooses what each program can read (return: None)

                ages page methods:
                    get_rights_ages: method used for get the minimum age of each right which can have one (return: dict ({name of the right: int}))
                    create_ages_page: method used for create the page where the administrator chooses the minimum age of each right (return: None)
    """

    # values which only exist in the current program, never saved
    _shownPerson = ""
    _removedPerson = ""

    def __init__(self, id: int = 0, readOnly: bool = True, classType: str = "PersonPages", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "PersonPages", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            InterfacePages.__init__(self,
                                    id=id,
                                    readOnly=readOnly,
                                    classType=classType,
                                    description=description,
                                    extraData=extraData,
                                    classId=classId,
                                    classLevel=classLevel,
                                    classCode=classCode,
                                    className=className,
                                    isActive=isActive,
                                    instanceVersion=instanceVersion,
                                    classDescription=classDescription,
                                    tags=tags,
                                    sourceName=sourceName,
                                    timeToLive=timeToLive,
                                    priority=priority
                                    )

        except Exception as error:
            raise error

    ###methods###
    """persons methods"""
    def get_user_manager(self):
        """
            method used for get the class which keeps the accounts and the persons

                return:
                    UserManager (None if the accounts are on another computer)
        """
        userManager = None
        identifier = self.get_application().get_user_identifier()

        if self.check_attribute_type_conformity(identifier, UserManager):
            userManager = identifier

        return userManager

    def get_person_manager(self):
        """
            method used for get the class which keeps the persons, with the preferences added by the mods of the interface

                return:
                    PersonManager (None if the persons are on another computer)
        """
        personManager = None

        if self.get_user_manager() is not None:
            personManager = self.get_user_manager().get_person_manager()
            personManager.get_preference_manager().set_class_registry(self.get_application().get_class_registry())

        return personManager

    def get_own_person(self):
        """
            method used for get the uuid of the person who uses the interface now

                return:
                    str ("" if its account is not linked to a person)
        """
        personUuid = ""

        # the session is only asked on this computer: another one can be slow to answer
        if self.get_user_manager() is not None:
            session = self.get_application().get_user_session()

            if session is not False:
                personUuid = self.get_user_manager().get_session_person(session.userSessionToken)

        return personUuid

    def can_change_preferences(self):
        """
            method used for know if the connected user can change the preferences of the person shown: its own ones, or all of them for an administrator

                return:
                    bool
        """
        return self.get_user_manager() is not None and (self.get_application().is_manager_shown() or self._shownPerson == self.get_own_person() != "")

    """pages methods"""
    def get_page_methods(self):
        """
            method used for get the method which creates each page

                return:
                    dict ({name of the page: method})
        """
        return {
            "persons": self.create_persons_page,
            "person": self.create_person_page,
            "personRelations": self.create_relations_page,
            "personPreferences": self.create_preferences_page,
            "personAuthorizations": self.create_accesses_page,
            "rightsAges": self.create_ages_page
        }

    def get_page_state(self, page: str):
        """
            method used for know if a page must be created again: all the values that it shows

                return:
                    list
        """
        personManager = self.get_person_manager()
        person = personManager.get_person(self._shownPerson)
        state = [self.get_application()._accountMessage]

        if page == "persons":
            state += [[(person.uuid, self.get_person_line(person)) for person in personManager.get_persons()]]
        elif page == "person":
            state += [self._removedPerson, self._shownPerson, person.personAge, [person.get_information(name) for name in PERSON_INFORMATIONS], self.get_accounts_names()]
        elif page == "personRelations":
            state += [self._shownPerson, person.personRelations, [(other.uuid, other.personName) for other in personManager.get_persons()]]
        elif page == "personPreferences":
            state += [self._shownPerson, person.personPreferences, [preference.uuid for preference in personManager.get_preference_manager().get_preferences()]]
        elif page == "personAuthorizations":
            state += [[(self.get_access_title(access), access.personAuthorizationAllowedInformations, access.personAuthorizationAskedInformations) for access in personManager.get_access_manager().get_accesses()]]
        else:
            state += [self.get_rights_ages()]

        return state

    def get_replacement_page(self, page: str):
        """
            method used for know which page must be shown in place of this one: the person was removed, or the accounts are on another computer

                return:
                    str ("" if the page can be shown)
        """
        replacementPage = ""

        if self.get_person_manager() is None:
            replacementPage = "home"
        elif page in ["person", "personRelations", "personPreferences"] and self.get_person_manager().get_person(self._shownPerson) is None:
            replacementPage = "persons"
        elif page == "personPreferences" and self.can_change_preferences() == False:
            replacementPage = "home"

        return replacementPage

    def show_page(self, page: str):
        """
            method used for show a page of the persons, without the last message and the texts not saved

                return:
                    None
        """
        self._removedPerson = ""
        self.forget_written_texts()
        self.get_application().show_account_page(page)

    def show_person(self, personUuid: str, page: str = "person"):
        """
            method used for show a page of a person

                return:
                    None
        """
        self._shownPerson = personUuid
        self.show_page(page)

    def add_actions(self, page: str, title: str, backPage: str, saveMethod=None):
        """
            method used for add the first card of a page: save and come back

                return:
                    ElementGrid (a page can add its own buttons)
        """
        application = self.get_application()
        application.add_account_message(page)
        card = application.create("ElementGrid", f"{page}Actions", cardTitle=title, containerColumns=2, containerSpacing=8, containerRowHeight=HOME_MINIMUM_LINE_HEIGHT, containerMaximumRowHeight=HOME_LINE_HEIGHT, elementColumns=application.get_window().containerColumns)

        if saveMethod is not None:
            card.add_element(application.create_button(f"{page}Save", application.get_text("save"), lambda value: saveMethod(), buttonIsMain=True))

        card.add_element(application.create_button(f"{page}Back", application.get_text("back"), lambda value: self.show_page(backPage)))
        application.get_window().add_page_element(page, card)

        return card

    def execute_work(self, rightIsChecked, method, *values):
        """
            method used for change a person, an access or an age in a thread, then show the result
            (rightIsChecked: method which says if the connected user can do it, called again at the last moment)

                return:
                    None
        """
        self.get_application().execute_account_work(self.do_work, rightIsChecked, method, *values)

    def do_work(self, rightIsChecked, method, *values):
        """
            method used by the thread of execute_work

                return:
                    None
        """
        if rightIsChecked() and method(*values):
            self.forget_written_texts()
            self.get_application().show_account_message("personChanged", "userChangedText", "good")
        else:
            self.get_application().show_account_message("personFailed", "personFailedText", "error")

    def refuse_text(self, text: str):
        """
            method used for tell which field is not conform: nothing is saved, and the texts stay in the fields

                return:
                    None
        """
        self.get_application().show_account_message("personFailed", "fieldRefused", "error", text)

    """persons list methods"""
    def get_person_line(self, person: Person):
        """
            method used for get the text of a person in the list: its name, its age and its account

                return:
                    str
        """
        application = self.get_application()
        parts = [person.personName]

        if person.personAge != UNKNOWN_AGE:
            parts.append(application.get_text("years", person.personAge))

        user = self.get_user_manager().get_person_user(person.uuid)

        if user is not None:
            parts.append(application.get_text("personAccount", user.userName))

        return " - ".join(parts)

    def create_persons_page(self):
        """
            method used for create the page of all the persons, only for an administrator

                return:
                    None
        """
        application = self.get_application()
        card = self.add_actions("persons", application.get_text("persons"), "account")
        card.add_element(application.create_button("showAccesses", application.get_text("personAuthorizations"), lambda value: self.show_page("personAuthorizations")))
        card.add_element(application.create_button("showAges", application.get_text("rightsAges"), lambda value: self.show_page("rightsAges")))

        card = application.create_list("personsCard", cardTitle=application.get_text("persons"), elementColumns=2)

        for person in self.get_person_manager().get_persons():
            card.add_element(application.create_button(f"person:{person.uuid}", self.get_person_line(person), lambda value, personUuid=person.uuid: self.show_person(personUuid)))

        application.get_window().add_page_element("persons", card)

        card = application.create_list("newPersonCard", cardTitle=application.get_text("newPerson"))
        card.add_element(application.create("TextInput", "newPersonName", inputText=application.get_text("userName"), inputMaxLength=MAX_PERSON_NAME_LENGTH))
        card.add_element(application.create_button("createPerson", application.get_text("add"), lambda value: self.ask_new_person(), buttonIsMain=True))
        card.set_return_method(self.ask_new_person)
        application.get_window().add_page_element("persons", card)

    def ask_new_person(self):
        """
            method used by the button which creates a person

                return:
                    None
        """
        self.execute_work(self.get_application().is_manager_shown, self.create_new_person, self.get_application().get_field_text("newPersonName").strip())

    def create_new_person(self, personName: str):
        """
            method used for create a person: its page allows to write its informations

                return:
                    bool
        """
        return personName != "" and self.get_person_manager().create_person(personName) is not None

    """person page methods"""
    def get_accounts_names(self):
        """
            method used for get the accounts which can be linked to the person shown: its own one, and the ones without person

                return:
                    list(str)
        """
        names = []

        for user in self.get_user_manager().get_users() or []:
            if user.userPersonUuid == self._shownPerson or self.get_person_manager().get_person(user.userPersonUuid) is None:
                names.append(user.userName)

        return names

    def get_contacts_texts(self, person: Person):
        """
            method used for get the contacts shown: the ones of the core, then the ones added by the programs

                return:
                    dict ({name: text})
        """
        return {**PERSON_CONTACTS, **{name: name for name in person.personContacts if name not in PERSON_CONTACTS}}

    def create_person_page(self):
        """
            method used for create the page of a person: its identity, its contacts, its account

                return:
                    None
        """
        application = self.get_application()
        person = self.get_person_manager().get_person(self._shownPerson)
        actions = self.add_actions("person", person.personName, "persons", self.save_person)
        actions.add_element(application.create_button("showRelations", application.get_text("relations"), lambda value: self.show_page("personRelations")))
        actions.add_element(application.create_button("showPreferences", application.get_text("preferences"), lambda value: self.show_page("personPreferences")))

        form = self.create_form("identityCard", application.get_text("identity"))

        for name in ["name", "firstName", "lastName"]:
            self.add_text_field(form, f"person:{name}", PERSON_INFORMATIONS[name]["text"], getattr(person, PERSON_INFORMATIONS[name]["attribute"]), MAX_PERSON_NAME_LENGTH)

        self.add_text_field(form, "person:birthDate", application.get_text("birthDateField"), PersonTool.get_date_text(person.personBirthDate), 10)
        ageText = application.get_text("unknownAge")

        if person.personAge != UNKNOWN_AGE:
            ageText = application.get_text("years", person.personAge)

        self.add_field(form, "personAge", PERSON_INFORMATIONS["age"]["text"], application.create("Label", "personAge", displayText=ageText))
        self.add_text_field(form, "person:language", application.get_text("languageField"), person.personLanguage, 6)
        self.add_text_field(form, "person:picture", application.get_text("pictureField"), person.personPicturePath, MAX_PERSON_LONG_TEXT_LENGTH)
        self.add_choice_field(form, "person:status", PERSON_INFORMATIONS["status"]["text"], person.personStatus, PERSON_STATUSES)
        application.get_window().add_page_element("person", form)

        form = self.create_form("contactsCard", PERSON_INFORMATIONS["contacts"]["text"])

        for name, text in self.get_contacts_texts(person).items():
            self.add_text_field(form, f"contact:{name}", text, person.personContacts.get(name, ""), MAX_PERSON_LONG_TEXT_LENGTH)

        application.get_window().add_page_element("person", form)

        form = self.create_form("linkCard", application.get_text("accountOfPerson"))
        user = self.get_user_manager().get_person_user(person.uuid)
        self.add_choice_field(form, "personUser", application.get_text("accountField"), getattr(user, "userName", ""), {"": application.get_text("noAccount"), **{name: name for name in self.get_accounts_names()}}, lambda userName, personUuid=person.uuid: self.execute_work(application.is_manager_shown, self.link_account, personUuid, userName))
        text = "removePerson"

        if self._removedPerson == self._shownPerson:
            text = "confirmRemoveUser"

        form.add_element(application.create_button("removePerson", application.get_text(text), lambda value: self.ask_person_removal()))
        application.get_window().add_page_element("person", form)

    def save_person(self):
        """
            method used by the button which saves the informations of the person shown

                return:
                    None
        """
        person = self.get_person_manager().get_person(self._shownPerson)

        if person is not None:
            values = {"personStatus": self.get_application().get_element("person:status").choiceValue}

            for name in ["name", "firstName", "lastName", "language", "picture"]:
                values[PERSON_INFORMATIONS[name]["attribute"]] = self.read_written_text(f"person:{name}")

            dateText = self.read_written_text("person:birthDate")
            values["personBirthDate"] = PersonTool.read_date(dateText)
            contacts = {name: self.read_written_text(f"contact:{name}") for name in self.get_contacts_texts(person)}
            values["personContacts"] = {name: text for name, text in contacts.items() if text != ""}

            if Person.check_name_conformity(values["personName"]) == False:
                self.refuse_text(PERSON_INFORMATIONS["name"]["text"])
            elif (dateText != "" and values["personBirthDate"] == "") or self.get_person_manager().is_born(values["personBirthDate"]) == False or Person.check_birth_date_conformity(values["personBirthDate"]) == False:
                self.refuse_text(PERSON_INFORMATIONS[PERSON_INFORMATION_BIRTH_DATE]["text"])
            elif Person.check_language_conformity(values["personLanguage"]) == False:
                self.refuse_text(PERSON_INFORMATIONS["language"]["text"])
            else:
                self.execute_work(self.get_application().is_manager_shown, self.get_person_manager().update_person, person.uuid, values)

    def link_account(self, personUuid: str, userName: str):
        """
            method used for choose the account of a person, "" for none

                return:
                    bool
        """
        success = True
        userManager = self.get_user_manager()
        lastUser = userManager.get_person_user(personUuid)

        if lastUser is not None and lastUser.userName != userName:
            success = userManager.set_user_person(lastUser.userName, "")

        if success and userName != "":
            success = userManager.set_user_person(userName, personUuid)

        return success

    def ask_person_removal(self):
        """
            method used by the button which removes a person: the first touch asks a confirmation

                return:
                    None
        """
        if self._removedPerson == self._shownPerson:
            self._removedPerson = ""
            self.execute_work(self.get_application().is_manager_shown, self.get_user_manager().remove_person, self._shownPerson)
        else:
            self._removedPerson = self._shownPerson
            self.get_application().ask_refresh()

    """relations page methods"""
    def create_relations_page(self):
        """
            method used for create the page of the family and of the friends of a person: what each other person is for it

                return:
                    None
        """
        application = self.get_application()
        person = self.get_person_manager().get_person(self._shownPerson)
        self.add_actions("personRelations", application.get_text("relationsOf", person.personName), "person")
        form = self.create_form("relationsCard", application.get_text("relations"))
        choices = {"": application.get_text("noRelation"), **{name: relation["text"] for name, relation in PERSON_RELATIONS.items()}}

        for other in self.get_person_manager().get_persons():
            if other.uuid != person.uuid:
                self.add_choice_field(form, f"relation:{other.uuid}", other.personName, person.personRelations.get(other.uuid, ""), choices, lambda relation, otherUuid=other.uuid, personUuid=person.uuid: self.execute_work(application.is_manager_shown, self.get_person_manager().set_relation, personUuid, otherUuid, relation))

        application.get_window().add_page_element("personRelations", form)

    """preferences page methods"""
    def get_groups(self):
        """
            method used for get the preferences by group: the groups of the core first, then the ones of the programs

                return:
                    dict ({name of the group: list(PersonPreference)})
        """
        groups = {name: [] for name in PERSON_PREFERENCE_GROUPS}

        for preference in self.get_person_manager().get_preference_manager().get_preferences():
            groups.setdefault(preference.personPreferenceGroup, []).append(preference)

        return {name: preferences for name, preferences in groups.items() if preferences != []}

    def create_preferences_page(self):
        """
            method used for create the page of the preferences of a person: one card for each group

                return:
                    None
        """
        application = self.get_application()
        person = self.get_person_manager().get_person(self._shownPerson)
        backPage = "account"

        if application.is_manager_shown():
            backPage = "person"

        self.add_actions("personPreferences", application.get_text("preferencesOf", person.personName), backPage, self.save_preferences)

        for name, preferences in self.get_groups().items():
            form = self.create_form(f"group:{name}", PERSON_PREFERENCE_GROUPS.get(name, name) or application.get_text("otherPreferences"))

            for preference in preferences:
                self.add_preference_field(form, preference, person.personPreferences.get(preference.personPreferenceName))

            application.get_window().add_page_element("personPreferences", form)

    def add_preference_field(self, form, preference: PersonPreference, value):
        """
            method used for add the field of a preference, which depends on its kind

                return:
                    None
        """
        application = self.get_application()
        name = f"preference:{preference.personPreferenceName}"
        text = preference.get_shown_text()
        choice = value

        # the value of a choice is never None
        if value is None:
            choice = ""

        if preference.personPreferenceKind == PERSON_PREFERENCE_KIND_BOOLEAN:
            self.add_choice_field(form, name, text, choice, {"": application.get_text("noPreference"), True: application.get_text("yes"), False: application.get_text("no")})
        elif preference.personPreferenceKind == PERSON_PREFERENCE_KIND_CHOICE:
            self.add_choice_field(form, name, text, choice, {"": application.get_text("noPreference"), **preference.personPreferenceChoices})
        elif preference.personPreferenceKind == PERSON_PREFERENCE_KIND_CHOICES:
            self.add_field(form, name, text, application.create("MultipleChoiceInput", name, inputChoices=[{"value": choice, "name": choiceText} for choice, choiceText in preference.personPreferenceChoices.items()], chosenValues=value or []))
        else:
            self.add_text_field(form, name, text, preference.write_text(value), MAX_PERSON_LONG_TEXT_LENGTH)

    def save_preferences(self):
        """
            method used by the button which saves the preferences: only the ones which changed are written

                return:
                    None
        """
        person = self.get_person_manager().get_person(self._shownPerson)
        values = {}
        refusedText = ""

        if person is not None:
            for preferences in self.get_groups().values():
                for preference in preferences:
                    field = self.get_application().get_element(f"preference:{preference.personPreferenceName}")

                    # a program can have added a preference since the creation of the page
                    if field is not None:
                        isConform, value = self.read_preference_field(field, preference)

                        if isConform == False:
                            refusedText = refusedText or preference.personPreferenceText
                        elif value != person.personPreferences.get(preference.personPreferenceName):
                            values[preference.personPreferenceName] = value

            if refusedText != "":
                self.refuse_text(refusedText)
            else:
                self.execute_work(self.can_change_preferences, self.get_person_manager().update_person, person.uuid, {"personPreferences": values})

    def read_preference_field(self, field, preference: PersonPreference):
        """
            method used for read the value chosen by the user

                return:
                    tuple ((bool: False if the text is refused), value (None without preference))
        """
        value = None
        isConform = True

        if preference.personPreferenceKind in [PERSON_PREFERENCE_KIND_BOOLEAN, PERSON_PREFERENCE_KIND_CHOICE]:
            if field.choiceValue != "":
                value = field.choiceValue
        elif preference.personPreferenceKind == PERSON_PREFERENCE_KIND_CHOICES:
            value = list(field.chosenValues) or None
        else:
            text = self.read_written_text(field.elementName)

            # an empty field erases the preference
            if text != "":
                value = preference.read_text(text)
                isConform = value is not None

        return isConform, value

    """accesses page methods"""
    def get_access_title(self, access: PersonAuthorization):
        """
            method used for get the text of a program

                return:
                    str
        """
        return f"{PERSON_AUTHORIZATION_KINDS[access.personAuthorizationKind]} : {access.personAuthorizationReader}"

    def get_information_text(self, name: str):
        """
            method used for get the text of an information or of a preference

                return:
                    str (the name if it is unknown)
        """
        text = name
        preference = self.get_person_manager().get_preference_manager().get_preference(name)

        if name in PERSON_INFORMATIONS:
            text = PERSON_INFORMATIONS[name]["text"]
        elif preference is not None:
            text = preference.personPreferenceText or name

        return text

    def create_accesses_page(self):
        """
            method used for create the page where the administrator chooses what each program can read

                return:
                    None
        """
        application = self.get_application()
        self.add_actions("personAuthorizations", application.get_text("personAuthorizations"), "persons")
        accesses = self.get_person_manager().get_access_manager().get_accesses()

        if accesses == []:
            card = application.create_list("noAccessCard", elementColumns=application.get_window().containerColumns)
            card.add_element(application.create("Label", "noAccess", displayText=application.get_text("noAccess")))
            application.get_window().add_page_element("personAuthorizations", card)

        for access in accesses:
            kind, reader = access.personAuthorizationKind, access.personAuthorizationReader
            card = application.create_list(f"access:{kind}:{reader}", cardTitle=self.get_access_title(access), elementColumns=2)

            # the ones already allowed stay in the list: they can be taken back
            for name in sorted([*access.personAuthorizationAskedInformations, *access.personAuthorizationAllowedInformations]):
                card.add_element(application.create_switch(f"access:{kind}:{reader}:{name}", self.get_information_text(name), name in access.personAuthorizationAllowedInformations, lambda isOn, kind=kind, reader=reader, name=name: self.execute_work(application.is_manager_shown, self.get_person_manager().get_access_manager().set_access, kind, reader, name, isOn)))

            card.add_element(application.create_button(f"forget:{kind}:{reader}", application.get_text("forgetAccess"), lambda value, kind=kind, reader=reader: self.execute_work(application.is_manager_shown, self.get_person_manager().get_access_manager().remove_access, kind, reader)))
            application.get_window().add_page_element("personAuthorizations", card)

    """ages page methods"""
    def get_rights_ages(self):
        """
            method used for get the minimum age of each right which can have one

                return:
                    dict ({name of the right: int})
        """
        rightManager = self.get_application().get_right_manager()

        return {right.userRightName: rightManager.get_minimum_age(right.userRightName) for right in rightManager.get_rights() if right.userRightIsForAdmin == False}

    def create_ages_page(self):
        """
            method used for create the page where the administrator chooses the minimum age of each right

                return:
                    None
        """
        application = self.get_application()
        rightManager = application.get_right_manager()
        self.add_actions("rightsAges", application.get_text("rightsAges"), "persons")
        card = application.create_list("agesText", elementColumns=application.get_window().containerColumns)
        card.add_element(application.create("Label", "agesHelp", displayText=application.get_text("agesHelp")))
        card.add_element(application.create("Label", "agesException", displayText=application.get_text("agesException")))
        application.get_window().add_page_element("rightsAges", card)
        form = self.create_form("agesCard", application.get_text("rightsAges"))

        for name, minimumAge in self.get_rights_ages().items():
            # an age written by a mod or by a file stays shown
            ages = sorted({*USER_RIGHTS_AGES, minimumAge})
            choices = {age: application.get_text("years", age) for age in ages}
            choices[0] = application.get_text("everyAge")
            self.add_choice_field(form, f"age:{name}", rightManager.get_right(name).get_shown_text(), minimumAge, choices, lambda age, name=name: self.execute_work(application.is_manager_shown, rightManager.set_right_minimum_age, name, age))

        application.get_window().add_page_element("rightsAges", form)
