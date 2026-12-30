"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from globalValues import HOUSE_ROOM_TYPES
from globalValues import HOUSE_ROOM_TYPE_KITCHEN
from classes.homeAutomation.houses.houseRooms.houseRoom import *
from tests.commons.commonClassTests_u import *

class Test_houseRoom_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the HouseRoom

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                static methods
                properties
                check methods
                have_type
                update
                to_dict and from_dict
                refusal of the mother
                __str__
    """

    coreClass = HouseRoom

    def setUp(self):
        self.instance = HouseRoom(houseRoomName="cuisine", houseRoomType=HOUSE_ROOM_TYPE_KITCHEN, houseRoomFloor=1, id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

    def test_class_conformity(self):
        assert isinstance(self.instance, MainClass)
        assert self.instance.classType == "HouseRoom"
        assert self.instance.className == "HouseRoom"
        assert self.instance.isConform == True

    def test_creation(self):
        assert (self.instance.houseRoomName, self.instance.houseRoomType, self.instance.houseRoomFloor) == ("cuisine", "kitchen", 1)

        room = HouseRoom()
        assert room.readOnly == True
        assert (room.houseRoomName, room.houseRoomType, room.houseRoomFloor) == ("", "", 0)

    def test_creation_with_bad_values(self):
        for values in ({"houseRoomName": 1}, {"houseRoomName": "a\nb"}, {"houseRoomType": None}, {"houseRoomType": " "}, {"houseRoomFloor": "1"}, {"houseRoomFloor": True}, {"id": "bad"}):
            with self.assertRaises(TypeError):
                HouseRoom(**values)

    def test_static_methods(self):
        for name in HOUSE_ROOM_TYPES + ["chambre d'été", "a" * 100]:
            assert HouseRoom.check_name_conformity(name) == True, name
        for name in ("", " a", "a\n", "a" * 101, 1, None):
            assert HouseRoom.check_name_conformity(name) == False, name

        for floor in (-2, 0, 12):
            assert HouseRoom.check_floor_conformity(floor) == True, floor
        for floor in (True, 1.5, "1", None):
            assert HouseRoom.check_floor_conformity(floor) == False, floor

    def test_properties(self):
        values = [("houseRoomName", "salon", "a\nb"), ("houseRoomType", "cave à vin", 1), ("houseRoomFloor", -1, "bad")]

        for name, value, badValue in values:
            setattr(self.instance, name, value)
            assert getattr(self.instance, name) == value

            with self.assertRaises(TypeError):
                setattr(self.instance, name, badValue)
            assert getattr(self.instance, name) == value

        assert self.instance.instanceVersion == 4

        self.instance.houseRoomName = ""
        self.instance.houseRoomType = ""
        assert (self.instance.houseRoomName, self.instance.houseRoomType) == ("", "")
        assert self.instance.isConform == True

        self.instance.lock()

        for name, value, badValue in values:
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, value)

    def test_check_methods(self):
        for name, badValue in (("houseRoomName", 1), ("houseRoomType", "a\nb"), ("houseRoomFloor", "1")):
            value = getattr(self.instance, name)
            assert getattr(self.instance, f"check_{name}_conformity")() == True

            setattr(self.instance, f"_{name}", badValue)
            assert getattr(self.instance, f"check_{name}_conformity")() == False
            assert self.instance.isConform == False
            assert self.instance.to_dict() == {}

            setattr(self.instance, f"_{name}", value)
            assert self.instance.isConform == True

    def test_have_type(self):
        assert self.instance.have_type(HOUSE_ROOM_TYPE_KITCHEN) == True
        assert self.instance.have_type("garage") == False
        assert self.instance.have_type(None) == False

    def test_update(self):
        assert self.instance.update({"houseRoomName": "bureau", "houseRoomType": "office", "houseRoomFloor": 2, "description": "new", "unknown": 1}) == True
        assert (self.instance.houseRoomName, self.instance.houseRoomType, self.instance.houseRoomFloor, self.instance.description) == ("bureau", "office", 2, "new")

        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False
        with self.assertRaises(TypeError):
            self.instance.update({"houseRoomFloor": "bad"})

        self.instance.lock()
        assert self.instance.update({"houseRoomName": "salon"}) == False

    def test_to_dict_and_from_dict(self):
        data = self.instance.to_dict()
        assert (data["houseRoomName"], data["houseRoomType"], data["houseRoomFloor"]) == ("cuisine", "kitchen", 1)

        room = HouseRoom(readOnly=False)
        assert room.from_dict(data) == True
        assert room == self.instance

        assert room.from_dict({**data, "houseRoomName": "salon", "houseRoomFloor": "bad"}) == False
        assert room.from_dict({"houseRoomName": "salon"}) == False
        assert room.from_dict("bad") == False
        assert room == self.instance

        room.lock()
        assert room.from_dict(data) == False

    def test_refusal_of_the_mother(self):
        data = self.instance.to_dict()

        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}
        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert self.instance.from_dict({**data, "houseRoomName": "salon"}) == False
        assert self.instance.houseRoomName == "cuisine"

    def test__str__(self):
        text = str(self.instance)
        for line in ("houseRoomName: cuisine", "houseRoomType: kitchen", "houseRoomFloor: 1"):
            assert line in text

        self.instance._houseRoomName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT
