"""extra import"""
import unittest

"""core imports"""
from classes.tools.personTools.personTool import *
from tests.commons.commonClassTests_u import *

class Test_personTool_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the PersonTool

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                dates
                sort
                records
    """

    coreClass = PersonTool

    def setUp(self):
        self.instance = PersonTool(id=1, readOnly=False)

    def test_creation(self):
        assert (self.instance.toolType, self.instance.toolName, self.instance.isConform) == ("personTool", "PersonTool", True)

        with self.assertRaises(TypeError):
            PersonTool(toolName=1)

    def test_dates(self):
        for text, date in [("8/3/2019", "2019-03-08"), ("08.03.2019", "2019-03-08"), ("2019-03-08", "2019-03-08"), ("8/3/19", ""), ("31/02/2019", ""), ("today", ""), ("", ""), (None, "")]:
            assert PersonTool.read_date(text) == date, text

        assert (PersonTool.get_date_text("2019-03-08"), PersonTool.get_date_text("08/03/2019"), PersonTool.get_date_text(None)) == ("08/03/2019", "", "")

    def test_sort(self):
        persons = [Person(personName=name) for name in ["zoé", "Léa", "anna"]]
        assert [person.personName for person in PersonTool.sort_persons([*persons, None])] == ["anna", "Léa", "zoé"]
        assert PersonTool.sort_persons(None) == []

    def test_records(self):
        class ModPerson(Person):
            pass

        person = Person(personName="Léa")
        record = PersonTool.get_record(person)
        assert (PersonTool.build_instance(record) == person, PersonTool.build_instance(record).uuid) == (True, person.uuid)
        # the class of a mod which is not here anymore: the one of the core is used
        modRecord = PersonTool.get_record(ModPerson(personName="Paul"))
        assert type(PersonTool.build_instance(modRecord)) in [Person, ModPerson]

        for badRecord in [None, {}, {"uuid": "a"}, {**record, "data": None}]:
            assert PersonTool.build_instance(badRecord) is None, badRecord
        assert PersonTool.get_record(None) == {}
