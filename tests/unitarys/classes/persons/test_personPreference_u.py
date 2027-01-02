"""extra import"""
import unittest

"""core imports"""
from classes.persons.personPreference import *
from tests.commons.commonClassTests_u import *

class Test_personPreference_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the PersonPreference

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                attributes
                update
                from_dict
                check_value
                texts
    """

    coreClass = PersonPreference

    def setUp(self):
        self.instance = PersonPreference(personPreferenceName="volume", personPreferenceText="Volume", personPreferenceGroup="music", personPreferenceKind="number", personPreferenceMinimum=0, personPreferenceMaximum=100, personPreferenceUnit="%", personPreferenceOwner="application:radio", id=1, readOnly=False)

    def get_values(self):
        """
            method used for get accepted and refused values of each attribute
        """
        return {
            "personPreferenceName": (["meteo.city", "a"], ["a b", "1a", 1, None]),
            "personPreferenceText": (["Ville", ""], [1, None, "two\nlines"]),
            "personPreferenceGroup": (["Météo", ""], [1, None, "two\nlines"]),
            "personPreferenceKind": (["number", "text"], ["other", "", 1, None]),
            "personPreferenceChoices": ([{"a": "A"}, {}], [[], {"a": 1}, {1: "a"}]),
            "personPreferenceMinimum": ([1, None], ["1", True, float("inf")]),
            "personPreferenceMaximum": ([50, None], ["1", True, float("nan")]),
            "personPreferenceUnit": (["°C", ""], [1, None, "a\nb"]),
            "personPreferenceOwner": (["mod:ambiance", ""], [1, None, "a\nb"])
        }

    def test_creation(self):
        preference = PersonPreference()
        assert (preference.personPreferenceName, preference.personPreferenceKind, preference.personPreferenceChoices, preference.isConform) == ("", "text", {}, True)
        assert (self.instance.isConform, "personPreferenceName: volume" in str(self.instance)) == (True, True)

    def test_attributes(self):
        for name, (goodValues, badValues) in self.get_values().items():
            for value in goodValues:
                setattr(self.instance, name, value)
                assert getattr(self.instance, name) == getattr(PersonPreference(**{name: value}), name) == value, name

            for value in badValues:
                with self.assertRaises(TypeError, msg=f"{name}: {value}"):
                    setattr(self.instance, name, value)

                # None: no list or dict given
                if value is not None:
                    with self.assertRaises(TypeError, msg=f"{name}: {value}"):
                        PersonPreference(**{name: value})

            with self.assertRaises(PermissionError):
                setattr(PersonPreference(), name, goodValues[0])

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
        assert self.instance.update({"unknownKey": 1}) == self.instance.update(None) == PersonPreference().update(newValues) == False

    def test_from_dict(self):
        other = PersonPreference(readOnly=False)
        assert other.from_dict(self.instance.to_dict()) == True
        assert other.to_dict() == self.instance.to_dict()

        text = str(other)
        for data in ({}, None, {**self.instance.to_dict(), "id": "bad"}, {**self.instance.to_dict(), "personPreferenceKind": 1}):
            assert other.from_dict(data) == False
            assert str(other) == text

        assert PersonPreference().from_dict(self.instance.to_dict()) == False


    def test_check_value(self):
        choices = {"warm": "Chaude", "cold": "Froide"}
        values = {
            "boolean": ([True, False], [1, "true", None]),
            "number": ([0, 20.5, 100], [-1, 101, True, "20", float("nan")]),
            "text": (["Lyon"], [1, "two\nlines", ["a"]]),
            "texts": ([["a", "b"]], ["a", [1], ["two\nlines"]]),
            "time": (["07:30", "23:59"], ["24:00", "7:30", "07:60", 730, "07:30\n"]),
            "choice": (["warm"], ["other", ["warm"], 1]),
            "choices": ([["warm", "cold"]], ["warm", ["other"], [1]])
        }

        for kind, (goodValues, badValues) in values.items():
            preference = PersonPreference(personPreferenceName="a", personPreferenceKind=kind, personPreferenceChoices=choices, personPreferenceMinimum=0, personPreferenceMaximum=100)

            for value in goodValues:
                assert preference.check_value(value) == True, (kind, value)
            for value in badValues:
                assert preference.check_value(value) == False, (kind, value)

    def test_texts(self):
        for kind, text, value in [("number", "20,5", 20.5), ("number", "20", 20), ("number", "warm", None), ("number", "inf", None), ("number", "200", None), ("time", "7h30", "07:30"), ("time", "24:30", None), ("texts", "jazz, rock,", ["jazz", "rock"]), ("text", " Lyon ", "Lyon"), ("text", None, None)]:
            preference = PersonPreference(personPreferenceName="a", personPreferenceKind=kind, personPreferenceMaximum=100)
            assert preference.read_text(text) == value, (kind, text)

        assert (self.instance.write_text(None), self.instance.write_text(20.5), self.instance.write_text(["a", "b"])) == ("", "20.5", "a, b")
        assert (self.instance.get_shown_text(), PersonPreference(personPreferenceName="a").get_shown_text()) == ("Volume (%)", "a")
