"""extra import"""
import unittest

"""core imports"""
from classes.persons.personAuthorization import *

class Test_personAuthorization_s(unittest.TestCase):
    """
        security testing class of the PersonAuthorization

            test list:
                a name can not write a false line in a log
                a locked instance does not change
    """

    def test_security_false_line(self):
        for value in ["a\nERROR false line", "a\r", "a\x1b[31m", "a\u2028b"]:
            with self.assertRaises(TypeError):
                PersonAuthorization(personAuthorizationReader=value)

    def test_security_locked(self):
        instance = PersonAuthorization(personAuthorizationReader="films", personAuthorizationAllowedInformations=["age"])
        content = str(instance)
        assert instance.update({"personAuthorizationReader": "b"}) == False
        assert str(instance) == content
