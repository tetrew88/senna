"""extra import"""
import unittest

"""core imports"""
from classes.tools.personTools.personTool import *
from tests.commons.commonToolTests_f import *

class Test_personTool_f(CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the PersonTool

            heritage:
                CommonToolTests_f

            test list:
                dates written by the user
    """

    coreClass = PersonTool
    baseData = {"id": 1, "readOnly": False}

    def test_scenario_date_written_by_the_user(self):
        date = PersonTool.read_date("8/3/2019")
        person = PersonTool.build_instance(PersonTool.get_record(Person(personName="Léa", personBirthDate=date)))
        assert PersonTool.get_date_text(person.personBirthDate) == "08/03/2019"
