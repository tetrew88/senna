"""extra import"""
import os
import tempfile
import unittest

"""core imports"""
from globalValues import HOUSE_ROOM_TYPE_BEDROOM
from globalValues import HOUSE_ROOM_TYPE_OFFICE
from classes.homeAutomation.houses.houseRooms.houseRoom import *

class Test_houseRoom_f(unittest.TestCase):
    """
        functional testing class of the HouseRoom

            test scenarios:
                1. A bedroom becomes an office: it is still the same room
                2. A room is saved in a file, then loaded after a restart
                3. A room is cloned: it is another room
    """

    def test_functional_life_of_a_room(self):
        room = HouseRoom(houseRoomName="chambre", houseRoomType=HOUSE_ROOM_TYPE_BEDROOM, houseRoomFloor=1, readOnly=False)
        uuid = room.uuid

        room.houseRoomName = "bureau"
        room.houseRoomType = HOUSE_ROOM_TYPE_OFFICE
        assert room.have_type(HOUSE_ROOM_TYPE_OFFICE) == True
        assert (room.uuid, room.houseRoomName, room.houseRoomFloor) == (uuid, "bureau", 1)

    def test_functional_saved_room(self):
        room = HouseRoom(houseRoomName="chambre d'été", houseRoomType="grenier", houseRoomFloor=2)

        with tempfile.TemporaryDirectory() as folder:
            filePath = os.path.join(folder, "room.json")

            with open(filePath, "w", encoding="utf-8") as file:
                file.write(room.to_json())
            with open(filePath, "r", encoding="utf-8") as file:
                loaded = HouseRoom.__init_from_json__(file.read())

        assert loaded == room
        assert loaded.uuid == room.uuid

    def test_functional_cloned_room(self):
        room = HouseRoom(houseRoomName="chambre")
        clone = room.clone()

        assert clone.houseRoomName == "chambre"
        assert clone.uuid != room.uuid
