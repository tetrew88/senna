"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.houses.house import *

class Test_house_s(unittest.TestCase):
    """
        security testing class of the House

            test list:
                a data can not choose a class which is not a room
                a name can not write a false line in a log
                a locked house does not change, its rooms neither
                a falsified data does not change the house
                two rooms can not have the same uuid
    """

    def setUp(self):
        self.kitchen = HouseRoom(houseRoomName="cuisine", readOnly=False)
        self.house = House(houseName="maison", houseRooms=[self.kitchen], readOnly=False)

    def test_security_class_chosen_by_the_data(self):
        data = self.house.to_dict()

        # the name of a class which is not a daughter of HouseRoom is never used
        for name in ("House", "MainClass", "ProcessTool", "os.system", "__import__"):
            data["houseRooms"][0]["roomClassName"] = name
            assert type(House.__init_from_dict__(data).houseRooms[0]) is HouseRoom

    def test_security_name_on_several_lines(self):
        for name in ("house\nERROR false line", "house\r", "house\x1b[31m", "house\x00", "a" * 1000000):
            with self.assertRaises(TypeError):
                self.house.houseName = name
        assert self.house.houseName == "maison"

    def test_security_locked_house(self):
        self.house.lock()
        checksum = self.house.checksum

        self.house.get_room(self.kitchen.uuid).houseRoomName = "salon"
        self.house.houseRooms[0].houseRoomName = "salon"
        self.house.get_rooms_by_name("cuisine")[0].houseRoomName = "salon"
        self.house.houseRooms.clear()
        assert self.house.add_room(HouseRoom()) == False
        assert self.house.remove_room(self.kitchen.uuid) == False
        assert self.house.checksum == checksum

    def test_security_falsified_data(self):
        data = self.house.to_dict()
        checksum = self.house.checksum

        for rooms in (None, "rooms", {}, [None], [{"roomClassName": "HouseRoom", "roomData": "bad"}], [{"roomClassName": "HouseRoom", "roomData": {**self.kitchen.to_dict(), "houseRoomName": 1}}]):
            assert self.house.from_dict({**data, "houseName": "falsified", "houseRooms": rooms}) == False
            assert self.house.checksum == checksum

    def test_security_same_uuid(self):
        data = self.house.to_dict()
        data["houseRooms"] = data["houseRooms"] * 2

        with self.assertRaises(TypeError):
            House.__init_from_dict__(data)
