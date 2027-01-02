"""extra import"""
import unittest

"""core imports"""
from classes.persons.person import *

class Test_person_f(unittest.TestCase):
    """
        functional testing class of the Person

            test scenarios:
                1. sent to another program, nothing is lost
    """

    def test_functional_transmission(self):
        instance = Person(personName="Léa", personBirthDate="2019-03-08", personPreferences={"lightColor": "blue"})
        for received in [Person.__init_from_bytes__(instance.to_bytes()), Person.__init_from_json__(instance.to_json())]:
            assert (received == instance, received.uuid, received.personName) == (True, instance.uuid, "Léa")
