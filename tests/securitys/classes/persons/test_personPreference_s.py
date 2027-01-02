"""extra import"""
import unittest

"""core imports"""
from classes.persons.personPreference import *

class Test_personPreference_s(unittest.TestCase):
    """
        security testing class of the PersonPreference

            test list:
                a name can not write a false line in a log
                a locked instance does not change
    """

    def test_security_false_line(self):
        for value in ["a\nERROR false line", "a\r", "a\x1b[31m", "a\u2028b"]:
            with self.assertRaises(TypeError):
                PersonPreference(personPreferenceName=value)

    def test_security_locked(self):
        instance = PersonPreference(personPreferenceName="a", personPreferenceKind="choice", personPreferenceChoices={"b": "B"})
        content = str(instance)
        assert instance.update({"personPreferenceName": "b"}) == False
        assert str(instance) == content
