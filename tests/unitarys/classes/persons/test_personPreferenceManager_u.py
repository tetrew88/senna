"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.persons.personPreferenceManager import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testPersons import *

class Test_personPreferenceManager_u(PersonsTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceManager

            heritage:
                PersonsTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                preferences of the core
                add_preference
                remove_preference
                preferences of the mods
    """

    coreClass = PersonPreferenceManager

    def setUp(self):
        PersonsTests.setUp(self)
        self.instance = self.manager.get_preference_manager()

    def test_creation(self):
        assert (self.instance.managerIsOpen, self.instance.preferencesCount, self.instance.isConform, "preferencesCount" in str(self.instance)) == (True, len(PERSON_PREFERENCES), True, True)

        with self.assertRaises(PermissionError):
            self.instance.preferencesCount = 1
        with self.assertRaises(TypeError):
            PersonPreferenceManager(managerName=1)

        self.instance._managerName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT

    def test_core_preferences(self):
        for preference in PersonPreferenceManager().get_preferences():
            assert preference.isConform == True
            assert preference.personPreferenceText == PERSON_PREFERENCES[preference.personPreferenceName]["text"]

        assert self.instance.get_preference("unknown") is None

    def test_add_preference(self):
        city = PersonPreference(personPreferenceName="meteo.city", personPreferenceText="Ville", personPreferenceOwner="application:meteo")
        assert self.instance.add_preference(city) == True
        # the program starts again: no event
        assert self.instance.add_preference(city.clone()) == True
        assert self.get_events_names() == ["PersonPreferenceRegistered"]
        # new version of the program
        assert self.instance.add_preference(PersonPreference(personPreferenceName="meteo.city", personPreferenceText="Commune", personPreferenceOwner="application:meteo")) == True
        assert self.instance.get_preference("meteo.city").personPreferenceText == "Commune"
        self.receivedEvents.clear()

        broken = city.clone(readOnly=False)
        broken._personPreferenceKind = "bad"
        withoutStorage = PersonPreferenceManager(readOnly=False)
        withoutStorage.on_event = self.receivedEvents.append
        for manager, preference, event in [(self.instance, None, "FailedRegisterPersonPreference"), (self.instance, broken, "FailedRegisterPersonPreference"), (self.instance, PersonPreference(), "FailedRegisterPersonPreference"), (withoutStorage, city, "FailedRegisterPersonPreference"), (self.instance, PersonPreference(personPreferenceName="age"), "PersonPreferenceAlreadyExists"), (self.instance, PersonPreference(personPreferenceName="wakeUpTime"), "PersonPreferenceAlreadyExists"), (self.instance, PersonPreference(personPreferenceName="meteo.city", personPreferenceOwner="application:other"), "PersonPreferenceAlreadyExists")]:
            assert manager.add_preference(preference) == False
            assert self.get_events_names() == [event]

        assert PersonPreferenceManager().add_preference(city) == False

        with mock.patch("classes.persons.personPreferenceManager.MAX_PROGRAMS_PREFERENCES", 1):
            assert self.instance.add_preference(PersonPreference(personPreferenceName="other")) == False
        assert self.receivedEvents[-1].subEvent == "too many preferences"

    def test_remove_preference(self):
        assert self.instance.add_preference(PersonPreference(personPreferenceName="meteo.city")) == self.instance.add_preference(PersonPreference(personPreferenceName="other")) == True
        self.receivedEvents.clear()
        assert self.instance.remove_preference("meteo.city") == True
        assert self.instance.remove_preference("meteo.city") == self.instance.remove_preference("wakeUpTime") == PersonPreferenceManager().remove_preference("other") == False
        self.break_storage(self.instance)
        assert self.instance.remove_preference("other") == False
        assert self.get_events_names() == ["PersonPreferenceUnregistered", "PersonPreferenceNotFound", "FailedUnregisterPersonPreference", "FailedUnregisterPersonPreference"]

    def test_mods_preferences(self):
        class Perfume(PersonPreference):
            def __init__(self):
                PersonPreference.__init__(self, personPreferenceName="perfume")

        class Crashed(PersonPreference):
            def __init__(self):
                raise RuntimeError("mod")

        class FalseAge(PersonPreference):
            def __init__(self):
                PersonPreference.__init__(self, personPreferenceName="age")

        registry = ClassRegistry(readOnly=False)
        for modClass in [Perfume, Crashed, FalseAge]:
            assert registry.register_class(modClass) == True
        assert self.instance.set_class_registry(registry) == True
        assert list(self.instance.get_mods_preferences()) == list(self.instance.get_mods_preferences()) == ["perfume"]
        assert self.instance.add_preference(PersonPreference(personPreferenceName="perfume")) == self.instance.remove_preference("perfume") == False
        assert self.instance.set_class_registry(None) == PersonPreferenceManager().set_class_registry(registry) == False
