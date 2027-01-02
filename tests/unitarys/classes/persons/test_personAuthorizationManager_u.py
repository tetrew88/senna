"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.persons.personAuthorizationManager import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testPersons import *

class Test_personAuthorizationManager_u(PersonsTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationManager

            heritage:
                PersonsTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                check_access
                ask_access
                remove_access
                refused changes
    """

    coreClass = PersonAuthorizationManager

    def setUp(self):
        PersonsTests.setUp(self)
        self.instance = self.manager.get_access_manager()

    def test_creation(self):
        assert (self.instance.managerIsOpen, self.instance.accessesCount, self.instance.isConform, "accessesCount: 0" in str(self.instance)) == (True, 0, True, True)

        with self.assertRaises(PermissionError):
            self.instance.accessesCount = 1
        with self.assertRaises(TypeError):
            PersonAuthorizationManager(managerName=1)

        self.instance._managerName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT

    def test_check_access(self):
        # refused, and asked to the administrator: only one event
        assert self.instance.check_access("mod", "ambiance", "lightColor", "Léa") == self.instance.check_access("mod", "ambiance", "lightColor", "Léa") == False
        assert (self.receivedEvents[-1].refusedPersonAuthorizationInformation, self.receivedEvents[-1].refusedPersonName) == ("lightColor", "Léa")
        assert self.get_events_names() == ["PersonAuthorizationChanged", "PersonAuthorizationRefused"]
        assert self.instance.get_access("mod", "ambiance").get_state("lightColor") == "asked"

        assert self.instance.set_access("mod", "ambiance", "lightColor", True) == self.instance.check_access("mod", "ambiance", "lightColor") == True
        # asking again never changes the choice
        assert self.instance.ask_access("mod", "ambiance", ["lightColor"]) == self.instance.is_allowed("mod", "ambiance", "lightColor") == True
        assert self.instance.set_access("mod", "ambiance", "lightColor", False) == True
        assert self.instance.is_allowed("mod", "ambiance", "lightColor") == False

    def test_ask_access(self):
        assert self.instance.ask_access("application", "films", ["age", "language"]) == True
        assert self.instance.get_accesses()[0].personAuthorizationAskedInformations == ["age", "language"]

        for kind, reader, names in [("other", "films", ["age"]), ("application", "", ["age"]), ("application", None, ["age"]), ("application", "films", []), ("application", "films", "age"), ("application", "films", [1])]:
            assert self.instance.ask_access(kind, reader, names) == False, (kind, reader, names)

    def test_remove_access(self):
        assert self.instance.check_access("application", "films", "age") == False
        assert self.instance.ask_access("application", "other", ["age"]) == True
        self.receivedEvents.clear()
        assert (self.instance.remove_access("application", "films"), self.instance.remove_access("application", "films")) == (True, False)
        # it asks again: the administrator sees it again
        assert self.instance.check_access("application", "films", "age") == False
        assert self.get_events_names() == ["PersonAuthorizationUnregistered", "PersonAuthorizationNotFound", "PersonAuthorizationChanged", "PersonAuthorizationRefused"]
        self.break_storage(self.instance)
        assert self.instance.remove_access("application", "other") == PersonAuthorizationManager().remove_access("application", "other") == False
        assert self.get_events_names() == ["FailedUnregisterPersonAuthorization"]

    def test_refused_changes(self):
        withoutStorage = PersonAuthorizationManager(readOnly=False)
        withoutStorage.on_event = self.receivedEvents.append
        assert withoutStorage.ask_access("mod", "a", ["age"]) == PersonAuthorizationManager().ask_access("mod", "a", ["age"]) == False
        assert self.receivedEvents[-1].subEvent == "storage not ready"

        with mock.patch("classes.persons.personAuthorizationManager.MAX_PERSON_AUTHORIZATIONS", 1), mock.patch("classes.persons.personAuthorizationManager.MAX_PROGRAMS_PREFERENCES", 1):
            assert self.instance.ask_access("mod", "a", ["age"]) == True
            assert self.instance.ask_access("mod", "b", ["age"]) == False
            assert self.receivedEvents[-1].subEvent == "too many programs"
            assert self.instance.ask_access("mod", "a", ["name"]) == False
            assert self.receivedEvents[-1].subEvent == "too many informations"
