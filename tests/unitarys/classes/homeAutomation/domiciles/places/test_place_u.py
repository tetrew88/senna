"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from globalValues import ROOM_TYPES
from globalValues import ROOM_TYPE_KITCHEN
from classes.homeAutomation.domiciles.places.place import *
from tests.commons.commonClassTests_u import *

class Test_domicilePlace_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the Place

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                static methods
                properties
                dimensions
                files
                placeId
                check methods
                have_type
                update
                to_dict and from_dict
                refusal of the mother
                __str__
    """

    coreClass = Place

    def setUp(self):
        self.instance = Place(placeName="cuisine", placeType=ROOM_TYPE_KITCHEN, placeLength=4, placeWidth=3.5, placeHeight=2.5, id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

    def test_class_conformity(self):
        assert isinstance(self.instance, MainClass)
        assert self.instance.classType == "Place"
        assert self.instance.className == "Place"
        assert self.instance.isConform == True

    def test_creation(self):
        assert (self.instance.placeName, self.instance.placeType) == ("cuisine", "kitchen")

        place = Place()
        assert place.readOnly == True
        assert (place.placeName, place.placeType) == ("", "")

    def test_creation_with_bad_values(self):
        for values in ({"placeName": 1}, {"placeName": "a\nb"}, {"placeType": None}, {"placeType": " "}, {"placePlanFile": "../plan.svg"}, {"placeModelFile": 1}, {"id": "bad"}):
            with self.assertRaises(TypeError):
                Place(**values)

    def test_static_methods(self):
        for name in ROOM_TYPES + ["chambre d'été", "a" * 100]:
            assert Place.check_name_conformity(name) == True, name
        for name in ("", " a", "a\n", "a" * 101, 1, None):
            assert Place.check_name_conformity(name) == False, name


    def test_properties(self):
        values = [("placeName", "salon", "a\nb"), ("placeType", "cave à vin", 1), ("placeLength", 5.5, 0), ("placeWidth", 2.0, "bad"), ("placeHeight", None, True), ("placePlanFile", "plans/cuisine.svg", "/etc/passwd"), ("placeModelFile", "cuisine.glb", "a\\b")]

        for name, value, badValue in values:
            setattr(self.instance, name, value)
            assert getattr(self.instance, name) == value

            with self.assertRaises(TypeError):
                setattr(self.instance, name, badValue)
            assert getattr(self.instance, name) == value

        assert self.instance.instanceVersion == 8

        self.instance.placeName = ""
        self.instance.placeType = ""
        assert (self.instance.placeName, self.instance.placeType) == ("", "")
        assert self.instance.isConform == True

        self.instance.lock()

        for name, value, badValue in values:
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, value)

    def test_dimensions(self):
        assert (self.instance.placeLength, self.instance.placeWidth, self.instance.placeHeight) == (4.0, 3.5, 2.5)
        assert (self.instance.placeSurface, self.instance.placeVolume) == (14.0, 35.0)

        # the dimensions are optional
        instance = Place(readOnly=False)
        assert (instance.placeLength, instance.placeWidth, instance.placeHeight, instance.placeSurface, instance.placeVolume) == (None, None, None, None, None)
        assert instance.isConform == True
        instance.placeLength = 4
        assert (type(instance.placeLength), instance.placeSurface) == (float, None)
        instance.placeWidth = 2
        assert (instance.placeSurface, instance.placeVolume) == (8.0, None)

        for name in ("placeLength", "placeWidth", "placeHeight"):
            for value in (0, -1, True, "4", float("nan"), float("inf"), 10 ** 400):
                assert Place.check_dimension_conformity(value) == False
                with self.assertRaises(TypeError):
                    setattr(instance, name, value)
                with self.assertRaises(TypeError):
                    Place(**{name: value})
            setattr(instance, name, None)
            assert getattr(instance, name) is None

        for name in ("placeSurface", "placeVolume", "placeId"):
            with self.assertRaises(PermissionError):
                setattr(instance, name, 1)

    def test_files(self):
        place = Place(placePlanFile="plans/cuisine été.svg", placeModelFile="models/kitchen.glb")
        assert (place.placePlanFile, place.placeModelFile) == ("plans/cuisine été.svg", "models/kitchen.glb")
        assert (Place().placePlanFile, Place().placeModelFile) == ("", "")

        for path in ("a.svg", "a/b/c.svg", "..a.svg", "a" * 200):
            assert Place.check_file_conformity(path) == True, path
        for path in ("", "/a.svg", "a//b.svg", "a/", "../a.svg", "a/../b.svg", "./a.svg", "a/.. /b.svg", "C:/a.svg", "a\\b.svg", "a\nb.svg", "a" * 201, 1, None):
            assert Place.check_file_conformity(path) == False, path

    def test_id(self):
        assert self.instance.placeId == self.instance.uuid
        assert self.instance.to_dict()["placeId"] == self.instance.uuid
        assert Place.__init_from_dict__(self.instance.to_dict()).placeId == self.instance.placeId
        assert self.instance.clone().placeId != self.instance.placeId

    def test_check_methods(self):
        for name, badValue in (("placeName", 1), ("placeType", "a\nb"), ("placeLength", "4"), ("placeWidth", 0), ("placeHeight", True), ("placePlanFile", None), ("placeModelFile", "..")):
            value = getattr(self.instance, name)
            assert getattr(self.instance, f"check_{name}_conformity")() == True

            setattr(self.instance, f"_{name}", badValue)
            assert getattr(self.instance, f"check_{name}_conformity")() == False
            assert self.instance.isConform == False
            assert self.instance.to_dict() == {}

            setattr(self.instance, f"_{name}", value)
            assert self.instance.isConform == True

    def test_have_type(self):
        assert self.instance.have_type(ROOM_TYPE_KITCHEN) == True
        assert self.instance.have_type("garage") == False
        assert self.instance.have_type(None) == False

    def test_update(self):
        assert self.instance.update({"placeName": "bureau", "placeType": "office", "placeLength": 6, "placeWidth": 5, "placeHeight": 3, "placePlanFile": "plan.svg", "placeModelFile": "model.glb", "description": "new", "unknown": 1}) == True
        assert (self.instance.placeName, self.instance.placeType, self.instance.description) == ("bureau", "office", "new")
        assert (self.instance.placeVolume, self.instance.placePlanFile, self.instance.placeModelFile) == (90.0, "plan.svg", "model.glb")

        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False
        with self.assertRaises(TypeError):
            self.instance.update({"placeLength": "bad"})

        self.instance.lock()
        assert self.instance.update({"placeName": "salon"}) == False

    def test_to_dict_and_from_dict(self):
        data = self.instance.to_dict()
        assert (data["placeName"], data["placeType"]) == ("cuisine", "kitchen")

        place = Place(readOnly=False)
        assert place.from_dict(data) == True
        assert place == self.instance

        assert place.from_dict({**data, "placeName": "salon", "placeLength": "bad"}) == False
        assert place.from_dict({"placeName": "salon"}) == False
        assert place.from_dict("bad") == False
        assert place == self.instance

        place.lock()
        assert place.from_dict(data) == False

    def test_refusal_of_the_mother(self):
        data = self.instance.to_dict()

        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}
        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert self.instance.from_dict({**data, "placeName": "salon"}) == False
        assert self.instance.placeName == "cuisine"

    def test__str__(self):
        text = str(self.instance)
        for line in ("placeName: cuisine", "placeType: kitchen", "placeLength: 4.0", f"placeId: {self.instance.uuid}"):
            assert line in text

        self.instance._placeName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT
