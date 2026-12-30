"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.houses.houseRooms.houseRoom import *

class Test_houseRoom_s(unittest.TestCase):
    """
        security testing class of the HouseRoom

            test list:
                a name can not write a false line in a log
                a very long name is refused
                a locked class does not change
                a falsified data does not create a room
    """

    def setUp(self):
        self.room = HouseRoom(houseRoomName="cuisine", houseRoomType="kitchen", readOnly=False)

    def test_security_name_on_several_lines(self):
        for attribute, value in (("houseRoomName", "cuisine"), ("houseRoomType", "kitchen")):
            for name in ("room\nERROR false line", "room\r", "room\x1b[31m", "room\x00", "room\u2028false line"):
                with self.assertRaises(TypeError):
                    setattr(self.room, attribute, name)
            assert getattr(self.room, attribute) == value

    def test_security_very_long_name(self):
        with self.assertRaises(TypeError):
            self.room.houseRoomName = "a" * 1000000
        assert self.room.houseRoomName == "cuisine"

    def test_security_locked_class(self):
        self.room.lock()
        checksum = self.room.checksum

        for name, value in (("houseRoomName", "salon"), ("houseRoomType", "office"), ("houseRoomFloor", 3)):
            with self.assertRaises(PermissionError):
                setattr(self.room, name, value)
        assert self.room.update({"houseRoomName": "salon"}) == False
        assert self.room.checksum == checksum

    def test_security_falsified_data(self):
        data = self.room.to_dict()

        for name, value in (("houseRoomName", ["cuisine"]), ("houseRoomType", {"a": 1}), ("houseRoomFloor", True), ("uuid", 1)):
            with self.assertRaises(TypeError):
                HouseRoom.__init_from_dict__({**data, name: value})
