"""extra import"""
import unittest

"""core imports"""
from classes.persons.personAuthorization import *

class Test_personAuthorization_f(unittest.TestCase):
    """
        functional testing class of the PersonAuthorization

            test scenarios:
                1. sent to another program, nothing is lost
    """

    def test_functional_transmission(self):
        instance = PersonAuthorization(personAuthorizationReader="films", personAuthorizationAllowedInformations=["age"])
        for received in [PersonAuthorization.__init_from_bytes__(instance.to_bytes()), PersonAuthorization.__init_from_json__(instance.to_json())]:
            assert (received == instance, received.uuid, received.personAuthorizationReader) == (True, instance.uuid, "films")
