"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.homeAutomation.domiciles.places.exteriors.exterior import *
from tests.commons.commonClassTests_u import *

class Test_exterior_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the Exterior

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                exteriorId
                to_dict and from_dict
                refusal of the mother
                __str__
    """

    coreClass = Exterior

    def setUp(self):
        self.instance = Exterior(placeName="jardin", placeType="garden", placeLength=4, placeWidth=3.5, placeHeight=2.5, placePlanFile="plan.svg", placeModelFile="model.glb", id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

    def test_class_conformity(self):
        assert isinstance(self.instance, Place)
        assert self.instance.classType == "Exterior"
        assert self.instance.className == "Exterior"
        assert self.instance.isConform == True

    def test_creation(self):
        assert (self.instance.placeName, self.instance.placeType, self.instance.placeSurface) == ("jardin", "garden", 14.0)
        assert (self.instance.placeHeight, self.instance.placePlanFile, self.instance.placeModelFile) == (2.5, "plan.svg", "model.glb")
        assert Exterior().readOnly == True
        assert Exterior().isConform == True

    def test_creation_with_bad_values(self):
        for values in ({"placeName": 1}, {"placeLength": 0}, {"id": "bad"}):
            with self.assertRaises(TypeError):
                Exterior(**values)

    def test_exteriorId(self):
        assert self.instance.exteriorId == self.instance.placeId == self.instance.uuid
        assert self.instance.to_dict()["exteriorId"] == self.instance.uuid
        with self.assertRaises(PermissionError):
            self.instance.exteriorId = "bad"

    def test_to_dict_and_from_dict(self):
        data = self.instance.to_dict()
        exterior = Exterior(readOnly=False)
        assert exterior.from_dict(data) == True
        assert exterior == self.instance

        assert exterior.from_dict({**data, "placeName": "other", "placeLength": "bad"}) == False
        assert exterior.from_dict("bad") == False
        assert exterior == self.instance

        exterior.lock()
        assert exterior.from_dict(data) == False

    def test_refusal_of_the_mother(self):
        data = self.instance.to_dict()

        with mock.patch.object(Place, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}
        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert self.instance.from_dict({**data, "placeName": "other"}) == False
        assert self.instance.placeName == "jardin"

    def test__str__(self):
        text = str(self.instance)
        for line in ("placeName: jardin", f"exteriorId: {self.instance.uuid}"):
            assert line in text

        self.instance._placeName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT
