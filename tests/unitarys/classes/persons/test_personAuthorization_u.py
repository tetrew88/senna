"""extra import"""
import unittest

"""core imports"""
from classes.persons.personAuthorization import *
from tests.commons.commonClassTests_u import *

class Test_personAuthorization_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorization

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                attributes
                update
                from_dict
                states
                name
    """

    coreClass = PersonAuthorization

    def setUp(self):
        self.instance = PersonAuthorization(personAuthorizationReader="films", personAuthorizationAllowedInformations=["age"], personAuthorizationAskedInformations=["language"], id=1, readOnly=False)

    def get_values(self):
        """
            method used for get accepted and refused values of each attribute
        """
        return {
            "personAuthorizationReader": (["meteo", "media:films"], [1, None, "two\nlines"]),
            "personAuthorizationKind": (["mod", "system", "application"], ["other", "", 1, None]),
            "personAuthorizationAllowedInformations": ([["name"], []], ["age", ["a", "a"], [1], [""]]),
            "personAuthorizationAskedInformations": ([["status"], []], ["age", ["a", "a"], [1], [""]])
        }

    def test_creation(self):
        authorization = PersonAuthorization()
        assert (authorization.personAuthorizationReader, authorization.personAuthorizationKind, authorization.personAuthorizationAllowedInformations, authorization.isConform) == ("", "application", [], True)
        assert (self.instance.isConform, "personAuthorizationReader: films" in str(self.instance)) == (True, True)

    def test_attributes(self):
        for name, (goodValues, badValues) in self.get_values().items():
            for value in goodValues:
                setattr(self.instance, name, value)
                assert getattr(self.instance, name) == getattr(PersonAuthorization(**{name: value}), name) == value, name

            for value in badValues:
                with self.assertRaises(TypeError, msg=f"{name}: {value}"):
                    setattr(self.instance, name, value)

                # None: no list or dict given
                if value is not None:
                    with self.assertRaises(TypeError, msg=f"{name}: {value}"):
                        PersonAuthorization(**{name: value})

            with self.assertRaises(PermissionError):
                setattr(PersonAuthorization(), name, goodValues[0])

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
        assert self.instance.update({"unknownKey": 1}) == self.instance.update(None) == PersonAuthorization().update(newValues) == False

    def test_from_dict(self):
        other = PersonAuthorization(readOnly=False)
        assert other.from_dict(self.instance.to_dict()) == True
        assert other.to_dict() == self.instance.to_dict()

        text = str(other)
        for data in ({}, None, {**self.instance.to_dict(), "id": "bad"}, {**self.instance.to_dict(), "personAuthorizationKind": 1}):
            assert other.from_dict(data) == False
            assert str(other) == text

        assert PersonAuthorization().from_dict(self.instance.to_dict()) == False


    def test_states(self):
        assert [self.instance.get_state(name) for name in ["age", "language", "contacts"]] == ["allowed", "asked", "refused"]
        assert self.instance.set_state("language", "allowed") == self.instance.set_state("age", "refused") == self.instance.set_state("contacts", "asked") == True
        assert (self.instance.personAuthorizationAllowedInformations, self.instance.personAuthorizationAskedInformations) == (["language"], ["contacts"])
        assert self.instance.set_state("age", "other") == self.instance.set_state("", "allowed") == PersonAuthorization().set_state("age", "allowed") == False

    def test_name(self):
        assert PersonAuthorization.get_access_name("application", "films") == "application:films"
