"""extra import"""
import threading
import unittest

"""core imports"""
from tests.commons.testHelpers.testPersons import *

class Test_personManager_f(PersonsTests, unittest.TestCase):
    """
        functional testing class of the PersonManager

            heritage:
                PersonsTests

            test scenarios:
                1. a family written by a program is read by another one, and after a restart
                2. several programs change the same person at the same time: nothing is lost
    """

    def test_functional_two_programs(self):
        other = self.create_person_manager()
        lea = self.manager.create_person("Léa", personBirthDate="2019-03-08")
        paul = other.create_person("Paul", personLanguage="fr")
        assert other.set_relation(lea.uuid, paul.uuid, "parent") == True
        assert self.manager.get_person(paul.uuid).personRelations == {lea.uuid: "child"}
        assert other.get_access_manager().set_access("system", "media", "relations", True) == True
        assert self.create_person_manager().read_information("system", "media", lea.uuid, "relations") == {paul.uuid: "parent"}

    def test_functional_same_time(self):
        lea = self.manager.create_person("Léa")
        values = {"dayTemperature": 20, "nightTemperature": 17, "wakeUpTime": "07:30", "musicVolume": 40}
        answers = []
        threads = [threading.Thread(target=lambda name=name, value=value, manager=self.create_person_manager(): answers.append(manager.set_preference(lea.uuid, name, value))) for name, value in values.items()]

        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(60)

        assert (answers, self.manager.get_person(lea.uuid).personPreferences) == ([True] * 4, values)
