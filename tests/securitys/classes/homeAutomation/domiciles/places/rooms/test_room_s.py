"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.domiciles.places.rooms.room import *

class Test_room_s(unittest.TestCase):
    """
        security testing class of the Room

            test list:
                a locked class does not change
                a falsified data does not create a room
                the identifier can not be chosen apart from the uuid
    """

    def setUp(self):
        self.room = Room(placeName="cuisine", placeType="kitchen")

    def test_security_locked_class(self):
        checksum = self.room.checksum

        with self.assertRaises(PermissionError):
            self.room.roomFloor = 3
        assert self.room.update({"roomFloor": 3}) == False
        assert self.room.checksum == checksum

    def test_security_falsified_data(self):
        with self.assertRaises(TypeError):
            Room.__init_from_dict__({**self.room.to_dict(), "roomFloor": True})

    def test_security_falsified_identifier(self):
        rebuilt = Room.__init_from_dict__({**self.room.to_dict(), "roomId": "false", "placeId": "false"})
        assert (rebuilt.roomId, rebuilt.placeId) == (self.room.uuid, self.room.uuid)
