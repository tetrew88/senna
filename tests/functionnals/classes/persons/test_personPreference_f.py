"""extra import"""
import unittest

"""core imports"""
from classes.persons.personPreference import *

class Test_personPreference_f(unittest.TestCase):
    """
        functional testing class of the PersonPreference

            test scenarios:
                1. sent to another program, nothing is lost
    """

    def test_functional_transmission(self):
        instance = PersonPreference(personPreferenceName="a", personPreferenceKind="choice", personPreferenceChoices={"b": "B"})
        for received in [PersonPreference.__init_from_bytes__(instance.to_bytes()), PersonPreference.__init_from_json__(instance.to_json())]:
            assert (received == instance, received.uuid, received.personPreferenceName) == (True, instance.uuid, "a")
