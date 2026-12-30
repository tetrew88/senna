"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.homeAutomation.houses.house import *
from tests.commons.commonClassTests_u import *

class HouseTestRoom(HouseRoom):
    """
        room of a mod, used by the tests
    """


class HouseTestSmallRoom(HouseTestRoom):
    """
        daughter of the room of a mod, used by the tests
    """


class Test_house_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the House

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                static methods
                properties
                rooms of a locked house
                check methods
                have and get methods
                add_room
                remove_room
                restore methods
                update
                to_dict and from_dict
                refusal of the mother
                __str__
    """

    coreClass = House

    def setUp(self):
        self.kitchen = HouseRoom(houseRoomName="Cuisine", houseRoomType="kitchen", readOnly=False)
        self.bedroom = HouseRoom(houseRoomName="chambre", houseRoomType="bedroom", houseRoomFloor=1, readOnly=False)
        self.cellar = HouseTestRoom(houseRoomName="cave", houseRoomFloor=-1, readOnly=False)
        self.instance = House(houseName="maison", houseRooms=[self.kitchen, self.bedroom, self.cellar], id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

    def test_class_conformity(self):
        assert isinstance(self.instance, MainClass)
        assert self.instance.classType == "House"
        assert self.instance.className == "House"
        assert self.instance.isConform == True

    def test_creation(self):
        assert self.instance.houseName == "maison"
        assert self.instance.houseRooms == [self.kitchen, self.bedroom, self.cellar]
        assert self.instance.houseRoomsCount == 3
        assert self.instance.houseFloors == [-1, 0, 1]

        house = House()
        assert house.readOnly == True
        assert (house.houseName, house.houseRooms, house.houseRoomsCount, house.houseFloors) == ("", [], 0, [])

        # the list given can be changed later without effect on the house
        rooms = [self.kitchen]
        house = House(houseRooms=rooms)
        rooms.append(self.bedroom)
        assert house.houseRoomsCount == 1

    def test_creation_with_bad_values(self):
        for values in ({"houseName": 1}, {"houseName": "a\nb"}, {"houseRooms": "bad"}, {"houseRooms": [1]}, {"houseRooms": [self.kitchen, self.kitchen]}, {"id": "bad"}):
            with self.assertRaises(TypeError):
                House(**values)

    def test_static_methods(self):
        assert House.check_name_conformity("maison d'été") == True
        for name in ("", " a", "a\n", "a" * 101, 1, None):
            assert House.check_name_conformity(name) == False, name

        assert House.check_rooms_conformity([]) == True
        assert House.check_rooms_conformity([self.kitchen, self.cellar]) == True
        for rooms in (None, (self.kitchen,), [None], [MainClass()], [self.kitchen, self.kitchen]):
            assert House.check_rooms_conformity(rooms) == False, rooms

        assert House.get_room_class("HouseRoom") is HouseRoom
        assert House.get_room_class("HouseTestRoom") is HouseTestRoom
        assert House.get_room_class("HouseTestSmallRoom") is HouseTestSmallRoom
        for name in ("MainClass", "House", "", None):
            assert House.get_room_class(name) is None, name

        assert House.get_restored_attributes_names() == ["houseRooms"]

    def test_properties(self):
        self.instance.houseName = "chalet"
        assert self.instance.houseName == "chalet"
        self.instance.houseRooms = [self.bedroom]
        assert self.instance.houseRooms == [self.bedroom]
        assert self.instance.instanceVersion == 3

        with self.assertRaises(TypeError):
            self.instance.houseName = "a\nb"
        with self.assertRaises(TypeError):
            self.instance.houseRooms = [self.bedroom, 1]
        assert (self.instance.houseName, self.instance.houseRooms) == ("chalet", [self.bedroom])

        self.instance.houseName = ""
        assert self.instance.isConform == True

        for name in ("houseRoomsCount", "houseFloors"):
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, 1)

        self.instance.lock()
        with self.assertRaises(PermissionError):
            self.instance.houseName = "maison"
        with self.assertRaises(PermissionError):
            self.instance.houseRooms = []

    def test_rooms_of_a_locked_house(self):
        # unlocked house: the list is a copy, the rooms are the ones of the house
        self.instance.houseRooms.clear()
        assert self.instance.houseRoomsCount == 3
        assert self.instance.houseRooms[0] is self.kitchen

        # locked house: the rooms are copies, with the same uuid
        self.instance.lock()
        room = self.instance.get_room(self.kitchen.uuid)
        assert room is not self.kitchen
        assert (room, room.uuid) == (self.kitchen, self.kitchen.uuid)

        room.houseRoomName = "garage"
        assert self.instance.houseRooms[0].houseRoomName == "Cuisine"

    def test_check_methods(self):
        for name, badValue in (("houseName", 1), ("houseRooms", [1])):
            value = getattr(self.instance, f"_{name}")
            assert getattr(self.instance, f"check_{name}_conformity")() == True

            setattr(self.instance, f"_{name}", badValue)
            assert getattr(self.instance, f"check_{name}_conformity")() == False
            assert self.instance.isConform == False
            assert self.instance.to_dict() == {}

            setattr(self.instance, f"_{name}", value)
            assert self.instance.isConform == True

    def test_have_and_get_methods(self):
        assert self.instance.have_room(self.bedroom.uuid) == True
        assert self.instance.get_room(self.bedroom.uuid) is self.bedroom

        for uuid in ("unknown", "", None):
            assert self.instance.have_room(uuid) == False
            assert self.instance.get_room(uuid) is None

        assert self.instance.get_rooms_by_name("cuisine") == [self.kitchen]
        assert self.instance.get_rooms_by_name("salon") == []
        assert self.instance.get_rooms_by_name(None) == []
        assert self.instance.get_rooms_by_type("bedroom") == [self.bedroom]
        assert self.instance.get_rooms_by_type("garage") == []
        assert self.instance.get_rooms_by_floor(-1) == [self.cellar]
        assert self.instance.get_rooms_by_floor(5) == []

    def test_add_room(self):
        # two rooms can have the same name
        secondBedroom = HouseRoom(houseRoomName="chambre")
        assert self.instance.add_room(secondBedroom) == True
        assert self.instance.houseRooms[-1] is secondBedroom
        assert len(self.instance.get_rooms_by_name("chambre")) == 2
        assert self.instance.instanceVersion == 2

        for room in (secondBedroom, None, "salon", MainClass()):
            assert self.instance.add_room(room) == False
        assert self.instance.houseRoomsCount == 4

        self.instance.lock()
        assert self.instance.add_room(HouseRoom()) == False

    def test_remove_room(self):
        assert self.instance.remove_room(self.bedroom.uuid) == True
        assert self.instance.houseRooms == [self.kitchen, self.cellar]
        assert self.instance.instanceVersion == 2
        assert self.instance.remove_room(self.bedroom.uuid) == False
        assert self.instance.remove_room(None) == False

        self.instance.lock()
        assert self.instance.remove_room(self.kitchen.uuid) == False
        assert self.instance.houseRoomsCount == 2

    def test_restore_methods(self):
        kitchenData = {"roomClassName": "HouseRoom", "roomData": self.kitchen.to_dict()}
        cellarData = {"roomClassName": "HouseTestRoom", "roomData": self.cellar.to_dict()}

        assert self.instance.restore_rooms([cellarData, kitchenData]) == True
        assert [type(room) for room in self.instance.houseRooms] == [HouseTestRoom, HouseRoom]
        assert [room.uuid for room in self.instance.houseRooms] == [self.cellar.uuid, self.kitchen.uuid]

        for roomsData, error in (("bad", TypeError), ([{}], KeyError), ([{**kitchenData, "roomClassName": 1}], TypeError), ([{**kitchenData, "roomData": {}}], KeyError), ([kitchenData, kitchenData], TypeError)):
            with self.assertRaises(error):
                self.instance.restore_rooms(roomsData)
        assert self.instance.houseRoomsCount == 2

        # unknown class, then class of a mod which fails: a simple HouseRoom replaces it
        assert type(self.instance.restore_room("UnknownRoom", self.cellar.to_dict())) is HouseRoom
        with mock.patch.object(HouseTestRoom, "restore_informations", side_effect=RuntimeError("mod")):
            assert type(self.instance.restore_room("HouseTestRoom", self.cellar.to_dict())) is HouseRoom

    def test_update(self):
        assert self.instance.update({"houseName": "chalet", "houseRooms": [self.bedroom], "description": "new", "unknown": 1}) == True
        assert (self.instance.houseName, self.instance.houseRooms, self.instance.description) == ("chalet", [self.bedroom], "new")

        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False
        with self.assertRaises(TypeError):
            self.instance.update({"houseRooms": "bad"})

        self.instance.lock()
        assert self.instance.update({"houseName": "maison"}) == False

    def test_to_dict_and_from_dict(self):
        data = self.instance.to_dict()
        assert data["houseName"] == "maison"
        assert [room["roomClassName"] for room in data["houseRooms"]] == ["HouseRoom", "HouseRoom", "HouseTestRoom"]
        assert data["houseRooms"][0]["roomData"] == self.kitchen.to_dict()

        house = House(readOnly=False)
        assert house.from_dict(data) == True
        assert house == self.instance

        assert house.from_dict({**data, "houseName": "chalet", "houseRooms": [1]}) == False
        assert house.from_dict({"houseName": "chalet"}) == False
        assert house.from_dict("bad") == False
        assert house == self.instance

        house.lock()
        assert house.from_dict(data) == False

    def test_refusal_of_the_mother(self):
        data = self.instance.to_dict()

        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}
        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert self.instance.from_dict({**data, "houseName": "chalet", "houseRooms": []}) == False
        assert (self.instance.houseName, self.instance.houseRoomsCount) == ("maison", 3)

    def test__str__(self):
        text = str(self.instance)
        assert "houseName: maison" in text
        assert "houseRooms: ['Cuisine', 'chambre', 'cave']" in text

        self.instance._houseName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT
