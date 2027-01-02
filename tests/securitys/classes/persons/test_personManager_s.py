"""extra import"""
import unittest

"""core imports"""
from globalValues import PERSON_INFORMATIONS
from classes.events.personEvents.personComparisonEvents.personDiffChecked import *
from classes.persons.person import Person
from tests.commons.testHelpers.testPersons import *

class Test_personManager_s(PersonsTests, unittest.TestCase):
    """
        security testing class of the PersonManager

            heritage:
                PersonsTests

            test list:
                the private values are never in the logs, in an event or readable in the files
                the private values are hidden in the comparison of two persons
                a program which has no access receives nothing, and can not change a preference of the core
                an error in the on_event of a mod does not prevent the change
    """
    secrets = {"personBirthDate": "1987-06-05", "personContacts": {"phone": "0611223344"}, "personLastName": "Secretname", "personPicturePath": "/secret/path.png", "personPreferences": {"foodAllergies": ["secretpeanut"]}}
    words = ["1987", "0611223344", "Secretname", "secret/path", "secretpeanut"]

    def test_security_private_values(self):
        lea = self.manager.create_person("Léa", **self.secrets)
        assert self.manager.update_person(lea.uuid, {"personContacts": {}}) == self.manager.update_person(lea.uuid, self.secrets) == True
        assert self.manager.set_preference(lea.uuid, "wakeUpTime", "secretpeanut") == False
        assert self.manager.update_person(lea.uuid, {"personBirthDate": "1987-06-99"}) == False
        assert self.manager.read_information("mod", "spy", lea.uuid, "birthDate") is None
        assert self.manager.remove_person(lea.uuid) == True
        assert self.manager.create_person("Léa", **self.secrets) is not None

        for event in self.receivedEvents:
            assert not any(word in str(event) for word in self.words), event.event

        directory = os.path.join(self.directory, "users")
        for name in os.listdir(directory):
            with open(os.path.join(directory, name), "rb") as file:
                content = file.read()
            assert not any(word.encode() in content for word in self.words), name

    def test_security_diff(self):
        event = PersonDiffChecked(readOnly=False)
        assert event.compare_instances(Person(**self.secrets), Person()) == True
        assert not any(word in str(event) for word in self.words)

    def test_security_program(self):
        lea = self.manager.create_person("Léa", **self.secrets)

        for name in [*PERSON_INFORMATIONS, "foodAllergies"]:
            assert self.manager.read_information("application", "spy", lea.uuid, name) is None, name

        assert self.manager.write_preference("application", "spy", lea.uuid, "foodAllergies", []) == False

    def test_security_crashed_mod(self):
        def on_event(event):
            raise RuntimeError("error of the mod")

        self.manager.on_event = on_event
        assert self.manager.create_person("Léa") is not None
