"""extra import"""
import unittest

"""core imports"""
from classes.persons.person import *

class Test_person_s(unittest.TestCase):
    """
        security testing class of the Person

            test list:
                a name can not write a false line in a log
                a locked instance does not change
    """

    def test_security_false_line(self):
        for value in ["a\nERROR false line", "a\r", "a\x1b[31m", "a\u2028b"]:
            with self.assertRaises(TypeError):
                Person(personName=value)

    def test_security_locked(self):
        instance = Person(personName="Léa", personBirthDate="2019-03-08", personPreferences={"lightColor": "blue"})
        content = str(instance)
        assert instance.update({"personName": "b"}) == False
        assert str(instance) == content
