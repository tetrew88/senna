"""extra import"""
import unittest

"""core imports"""
from classes.persons.personManager import *
from classes.persons.personPreference import PersonPreference
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testPersons import *

class Test_personManager_u(PersonsTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the PersonManager

            heritage:
                PersonsTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                managers
                create_person
                add_person
                update_person
                remove_person
                relations
                preferences
                programs
                damaged records
    """

    coreClass = PersonManager

    def setUp(self):
        PersonsTests.setUp(self)
        self.instance = self.manager

    def test_creation(self):
        assert (self.instance.managerIsOpen, self.instance.personsCount, self.instance.isConform, "personsCount: 0" in str(self.instance)) == (True, 0, True, True)

        with self.assertRaises(PermissionError):
            self.instance.personsCount = 1
        with self.assertRaises(TypeError):
            PersonManager(managerName=1)

        self.instance._managerName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT
        # without storage, there is nothing
        assert PersonManager(readOnly=False).get_persons() == []

    def test_managers(self):
        preferences, accesses = PersonPreferenceManager(), PersonAuthorizationManager()
        assert self.instance.set_preference_manager(preferences) == self.instance.set_access_manager(accesses) == True
        assert self.instance.get_preference_manager() is preferences and self.instance.get_access_manager() is accesses
        assert self.instance.set_preference_manager(None) == self.instance.set_access_manager(None) == PersonManager().set_preference_manager(preferences) == False

    def test_create_person(self):
        lea = self.instance.create_person("Léa", personBirthDate="2019-03-08")
        paul = self.instance.create_person("Paul")
        assert [person.personName for person in self.instance.get_persons()] == ["Léa", "Paul"]
        assert (self.instance.get_person(lea.uuid).uuid, self.instance.get_person_age(lea.uuid) >= 7, self.instance.get_person_age(paul.uuid), self.instance.get_person_age("unknown")) == (lea.uuid, True, -1, -1)
        assert self.instance.get_person("unknown") is self.instance.get_person(None) is None
        assert self.get_events_names() == ["PersonRegistered", "PersonRegistered"]

        # a copy: only update_person changes the saved one
        self.instance.get_person(lea.uuid).personName = "other"
        assert self.instance.get_person(lea.uuid).personName == "Léa"

        for name, values, event in [("LÉA", {}, "PersonAlreadyExists"), ("", {}, "FailedRegisterPerson"), ("a\nb", {}, "FailedRegisterPerson"), ("Zoé", {"personBirthDate": "2999-01-01"}, "FailedRegisterPerson"), ("Zoé", {"personPreferences": {"unknown": 1}}, "FailedRegisterPerson"), ("Zoé", {"personStatus": "other"}, "FailedRegisterPerson")]:
            assert self.instance.create_person(name, **values) is None
            assert self.get_events_names() == [event], name

    def test_add_person(self):
        person = Person(personName="Léa")
        assert PersonManager().add_person(person) == self.instance.add_person(None) == False
        withoutStorage = PersonManager(readOnly=False)
        withoutStorage.on_event = self.receivedEvents.append
        assert withoutStorage.add_person(person) == False
        self.break_storage(self.instance)
        assert self.instance.add_person(person) == False
        assert [event.subEvent for event in self.receivedEvents] == ["person not conform", "storage not ready", "person not saved"]

    def test_update_person(self):
        lea = self.instance.create_person("Léa")
        self.instance.create_person("Paul")
        self.receivedEvents.clear()
        assert self.instance.update_person(lea.uuid, {"personBirthDate": "2019-03-08", "personContacts": {"phone": "0102"}}) == True
        assert sorted((event.changedPersonInformation, event.changedPersonInformationState) for event in self.receivedEvents) == [("birthDate", "defined"), ("contacts", "defined")]
        self.receivedEvents.clear()
        assert self.instance.update_person(lea.uuid, {"personBirthDate": ""}) == True
        assert (self.receivedEvents[0].changedPersonInformation, self.receivedEvents[0].changedPersonInformationState) == ("birthDate", "erased")
        self.receivedEvents.clear()
        # nothing new: no event
        assert self.instance.update_person(lea.uuid, {"personName": "Léa"}) == True
        assert self.receivedEvents == []

        for values, problem in [(None, "value not conform"), ({"personRelations": {}}, "value not conform"), ({"personStatus": "other"}, "value not conform"), ({"personPreferences": {"a b": 1}}, "value not conform"), ({"personName": "paul"}, "name already used"), ({"personBirthDate": "2999-01-01"}, "birth date in the future"), ({"personPreferences": {"dayTemperature": 90}}, "preference unknown or not conform")]:
            assert self.instance.update_person(lea.uuid, values) == False
            assert self.receivedEvents[-1].subEvent == problem

        self.receivedEvents.clear()
        assert self.instance.update_person("unknown", {}) == False
        self.break_storage(self.instance)
        assert self.instance.update_person(lea.uuid, {"personName": "Zoé"}) == False
        assert self.get_events_names() == ["PersonNotFound", "FailedChangePersonInformation"]
        assert PersonManager().update_person(lea.uuid, {}) == False

    def test_remove_person(self):
        lea, paul = self.instance.create_person("Léa"), self.instance.create_person("Paul")
        assert self.instance.set_relation(lea.uuid, paul.uuid, "parent") == True
        self.receivedEvents.clear()
        assert (self.instance.remove_person(paul.uuid), self.instance.remove_person(paul.uuid)) == (True, False)
        assert self.instance.get_person(lea.uuid).personRelations == {}
        self.break_storage(self.instance)
        assert self.instance.remove_person(lea.uuid) == PersonManager().remove_person(lea.uuid) == False
        assert self.get_events_names() == ["PersonUnregistered", "PersonNotFound", "FailedUnregisterPerson"]

    def test_relations(self):
        lea, paul = self.instance.create_person("Léa"), self.instance.create_person("Paul")
        assert self.instance.set_relation(lea.uuid, paul.uuid, "parent") == True
        assert (self.instance.get_person(lea.uuid).personRelations, self.instance.get_person(paul.uuid).personRelations) == ({paul.uuid: "parent"}, {lea.uuid: "child"})
        assert self.instance.set_relation(lea.uuid, paul.uuid, "") == True
        assert (self.instance.get_person(lea.uuid).personRelations, self.instance.get_person(paul.uuid).personRelations) == ({}, {})
        self.receivedEvents.clear()

        for otherUuid, relation in [("unknown", "parent"), (lea.uuid, "parent"), (paul.uuid, "boss"), (paul.uuid, None)]:
            assert self.instance.set_relation(lea.uuid, otherUuid, relation) == False
        self.break_storage(self.instance)
        assert self.instance.set_relation(lea.uuid, paul.uuid, "parent") == PersonManager().set_relation(lea.uuid, paul.uuid, "parent") == False
        assert self.get_events_names() == ["PersonNotFound"] + ["FailedChangePersonInformation"] * 4

    def test_preferences(self):
        lea = self.instance.create_person("Léa")
        assert self.instance.set_preference(lea.uuid, "dayTemperature", 20.5) == self.instance.set_preference(lea.uuid, "wakeUpTime", "07:30") == True
        assert self.instance.set_preference(lea.uuid, "dayTemperature", None) == True
        assert self.instance.get_person(lea.uuid).personPreferences == {"wakeUpTime": "07:30"}

        for personUuid, name, value in [("unknown", "wakeUpTime", "07:30"), (lea.uuid, "unknown", 1), (lea.uuid, "wakeUpTime", "27:30"), (lea.uuid, "a b", 1)]:
            assert self.instance.set_preference(personUuid, name, value) == False

    def test_programs(self):
        lea = self.instance.create_person("Léa", personBirthDate="2019-03-08")
        assert [self.instance.is_information_known(name) for name in ["age", "wakeUpTime", "unknown", None]] == [True, True, False, False]
        assert self.instance.read_information("application", "films", lea.uuid, "age") is None
        assert self.instance.get_access_manager().set_access("application", "films", "age", True) == True
        assert self.instance.read_information("application", "films", lea.uuid, "age") >= 7
        # another kind of program with the same name is another program
        assert self.instance.read_information("mod", "films", lea.uuid, "age") is None
        assert self.instance.read_information("application", "films", "unknown", "age") is self.instance.read_information("application", "films", lea.uuid, "unknown") is None

        preference = PersonPreference(personPreferenceName="films.room", personPreferenceOwner="application:films")
        assert self.instance.get_preference_manager().add_preference(preference) == True
        assert self.instance.write_preference("application", "films", lea.uuid, "films.room", "Salon") == True
        assert self.instance.read_information("application", "films", lea.uuid, "films.room") == "Salon"
        assert self.instance.write_preference("application", "other", lea.uuid, "films.room", "x") == self.instance.write_preference("application", "films", lea.uuid, "wakeUpTime", "07:30") == False

    def test_damaged_records(self):
        lea = self.instance.create_person("Léa")
        records = self.instance._elementStorage.read_elements()
        assert self.instance._elementStorage.save_element({"uuid": "damaged", "data": {"personName": 1}}) == True
        assert self.instance._elementStorage.save_element({**records[0], "uuid": "another key"}) == True
        assert [person.uuid for person in self.instance.get_persons()] == [lea.uuid]
