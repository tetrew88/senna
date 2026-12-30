"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.homeAutomation.domiciles.places.rooms.room import *
from tests.commons.commonClassTests_u import *

class Test_room_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the Room

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                roomId
                floor
                update
                to_dict and from_dict
                refusal of the mother
                __str__
    """

    coreClass = Room

    def setUp(self):
        self.instance = Room(placeName="cuisine", placeType="kitchen", roomFloor=1, placeLength=4, placeWidth=3.5, placeHeight=2.5, placePlanFile="plan.svg", placeModelFile="model.glb", id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

    def test_class_conformity(self):
        assert isinstance(self.instance, Place)
        assert self.instance.classType == "Room"
        assert self.instance.className == "Room"
        assert self.instance.isConform == True

    def test_creation(self):
        assert (self.instance.placeName, self.instance.placeType, self.instance.placeSurface) == ("cuisine", "kitchen", 14.0)
        assert (self.instance.placeHeight, self.instance.placePlanFile, self.instance.placeModelFile) == (2.5, "plan.svg", "model.glb")
        assert (self.instance.roomFloor, Room().roomFloor) == (1, 0)
        assert Room().readOnly == True
        assert Room().isConform == True

    def test_creation_with_bad_values(self):
        for values in ({"placeName": 1}, {"placeLength": 0}, {"roomFloor": "1"}, {"roomFloor": True}, {"id": "bad"}):
            with self.assertRaises(TypeError):
                Room(**values)

    def test_roomId(self):
        assert self.instance.roomId == self.instance.placeId == self.instance.uuid
        assert self.instance.to_dict()["roomId"] == self.instance.uuid
        with self.assertRaises(PermissionError):
            self.instance.roomId = "bad"

    def test_floor(self):
        for floor in (-2, 0, 12):
            assert Room.check_floor_conformity(floor) == True
            self.instance.roomFloor = floor
            assert self.instance.roomFloor == floor
        for floor in (True, 1.5, "1", None):
            assert Room.check_floor_conformity(floor) == False
            with self.assertRaises(TypeError):
                self.instance.roomFloor = floor
        assert self.instance.roomFloor == 12

        self.instance._roomFloor = "1"
        assert self.instance.check_roomFloor_conformity() == False
        assert self.instance.isConform == False
        assert self.instance.to_dict() == {}

        self.instance.lock()
        with self.assertRaises(PermissionError):
            self.instance.roomFloor = 1

    def test_update(self):
        assert self.instance.update({"roomFloor": 2, "placeName": "salon", "unknown": 1}) == True
        assert (self.instance.roomFloor, self.instance.placeName) == (2, "salon")
        assert self.instance.update({"roomFloor": 3}) == True
        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False

        self.instance.lock()
        assert self.instance.update({"roomFloor": 2}) == False

    def test_to_dict_and_from_dict(self):
        data = self.instance.to_dict()
        room = Room(readOnly=False)
        assert room.from_dict(data) == True
        assert room == self.instance

        assert room.from_dict({**data, "placeName": "other", "roomFloor": "bad"}) == False
        assert room.from_dict("bad") == False
        assert room == self.instance

        room.lock()
        assert room.from_dict(data) == False

    def test_refusal_of_the_mother(self):
        data = self.instance.to_dict()

        with mock.patch.object(Place, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}
        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert self.instance.from_dict({**data, "placeName": "other"}) == False
        assert self.instance.placeName == "cuisine"

    def test__str__(self):
        text = str(self.instance)
        for line in ("placeName: cuisine", f"roomId: {self.instance.uuid}", "roomFloor: 1"):
            assert line in text

        self.instance._placeName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT
