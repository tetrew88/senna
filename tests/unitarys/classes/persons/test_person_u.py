"""extra import"""
import unittest

"""core imports"""
from freezegun import freeze_time
from classes.persons.person import *
from tests.commons.commonClassTests_u import *

class Test_person_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the Person

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                attributes
                update
                from_dict
                age
                informations
                preferences
                static checks
    """

    coreClass = Person

    def setUp(self):
        self.instance = Person(personName="Léa", personFirstName="Léa", personLastName="Martin", personBirthDate="2019-03-08", personPicturePath="photos/lea.png", personLanguage="fr", personContacts={"phone": "0102"}, personRelations={"uuid-paul": "parent"}, personPreferences={"dayTemperature": 20.5}, id=1, readOnly=False)

    def get_values(self):
        """
            method used for get accepted and refused values of each attribute
        """
        return {
            "personName": (["new", "x" * 100], [1, None, "x" * 101, "two\nlines", " space"]),
            "personStatus": (["guest", "resident", "relative"], ["", "other", None, 1]),
            "personFirstName": (["new", ""], [1, None, "x" * 201, "two\nlines"]),
            "personLastName": (["new", ""], [1, None, "x" * 201, "two\nlines"]),
            "personBirthDate": (["2000-02-29", ""], ["2001-02-29", "08/03/2019", "1899-12-31", 20190308, None]),
            "personPicturePath": (["a.png", ""], [1, None, "x" * 1001, "a\nb"]),
            "personLanguage": (["fr", "fr-FR", ""], ["french", "FR", "fr\n", 1, None]),
            "personContacts": ([{"email": "a@b.fr"}, {}], [[], {"phone": ""}, {"phone": 1}, {"": "a"}, {str(index): "a" for index in range(51)}]),
            "personRelations": ([{"uuid-lea": "friend"}, {}], [[], {"uuid": "boss"}, {"uuid": 1}, {"": "friend"}]),
            "personPreferences": ([{"meteo.city": "Lyon", "musicStyles": ["jazz"], "filmSubtitles": False}, {}], [[], {"1a": 1}, {"a b": 1}, {"a": None}, {"a": float("inf")}, {"a": [["b"]]}, {"a": "two\nlines"}])
        }

    def test_creation(self):
        person = Person()
        assert (person.personName, person.personStatus, person.personAge, person.personAgeGroup, person.isConform) == ("", "resident", -1, "", True)
        assert (self.instance.isConform, "personName: Léa" in str(self.instance)) == (True, True)

        # the values given stay the ones of the caller
        contacts = {"phone": "0102"}
        person = Person(personContacts=contacts)
        contacts["phone"] = "other"
        person.personContacts["phone"] = "other"
        assert person.personContacts == {"phone": "0102"}

        for name in ["personAge", "personAgeGroup"]:
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, 12)

    def test_attributes(self):
        for name, (goodValues, badValues) in self.get_values().items():
            for value in goodValues:
                setattr(self.instance, name, value)
                assert getattr(self.instance, name) == getattr(Person(**{name: value}), name) == value, name

            for value in badValues:
                with self.assertRaises(TypeError, msg=f"{name}: {value}"):
                    setattr(self.instance, name, value)

                # None: no list or dict given
                if value is not None:
                    with self.assertRaises(TypeError, msg=f"{name}: {value}"):
                        Person(**{name: value})

            with self.assertRaises(PermissionError):
                setattr(Person(), name, goodValues[0])

            backup = getattr(self.instance, name)
            setattr(self.instance, f"_{name}", badValues[0])
            assert getattr(self.instance, f"check_{name}_conformity")() == False
            assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)
            setattr(self.instance, f"_{name}", backup)

        self.instance._id = "bad"
        assert self.instance.check_attributes_conformity() == False

    def test_update(self):
        newValues = {name: values[0][0] for name, values in self.get_values().items()}
        assert self.instance.update({**newValues, "unknownKey": 1}) == True
        assert {name: getattr(self.instance, name) for name in newValues} == newValues
        assert self.instance.update({"description": "new"}) == True
        assert self.instance.update({"unknownKey": 1}) == self.instance.update(None) == Person().update(newValues) == False

    def test_from_dict(self):
        other = Person(readOnly=False)
        assert other.from_dict(self.instance.to_dict()) == True
        assert other.to_dict() == self.instance.to_dict()

        text = str(other)
        for data in ({}, None, {**self.instance.to_dict(), "id": "bad"}, {**self.instance.to_dict(), "personStatus": 1}):
            assert other.from_dict(data) == False
            assert str(other) == text

        assert Person().from_dict(self.instance.to_dict()) == False


    def test_age(self):
        for now, age, ageGroup in [("2027-03-07", 7, "child"), ("2027-03-08", 8, "child"), ("2032-03-08", 13, "teenager"), ("2037-03-08", 18, "adult")]:
            with freeze_time(f"{now} 12:00:00"):
                assert (self.instance.personAge, self.instance.personAgeGroup) == (age, ageGroup), now

        with freeze_time("2031-01-02 12:00:00"):
            assert (self.instance.is_old_enough(11), self.instance.is_old_enough(12), Person().is_old_enough(0)) == (True, False, False)

    def test_informations(self):
        expected = {"name": "Léa", "firstName": "Léa", "language": "fr", "birthDate": "2019-03-08", "contacts": {"phone": "0102"}, "relations": {"uuid-paul": "parent"}, "dayTemperature": 20.5, "unknown": None}
        assert {name: self.instance.get_information(name) for name in expected} == expected
        # what is not written is None, never an empty text or -1
        assert [Person().get_information(name) for name in ["firstName", "age", "contacts", "birthDate"]] == [None] * 4

    def test_preferences(self):
        assert self.instance.set_preference("wakeUpTime", "07:30") == True
        assert self.instance.set_preference("dayTemperature", None) == True
        assert self.instance.personPreferences == {"wakeUpTime": "07:30"}
        assert self.instance.set_preference("a b", 1) == self.instance.set_preference("a", {}) == Person().set_preference("a", 1) == False

    def test_static_checks(self):
        assert Person.check_name_conformity("") == False
        assert "personName" not in Person.get_hidden_attributes_names() and "personBirthDate" in Person.get_hidden_attributes_names()
