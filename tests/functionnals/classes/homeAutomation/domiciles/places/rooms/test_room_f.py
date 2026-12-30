"""extra import"""
import unittest

"""core imports"""
from globalValues import ROOM_TYPES
from classes.homeAutomation.domiciles.places.rooms.room import *

class PaintedTestRoomOfMod(Room):
    """
        example of mod: a room which knows the color of its walls
    """
    @property
    def color(self):
        return self.extraData.get("color", "")


class Test_room_f(unittest.TestCase):
    """
        functional testing class of the Room

            test scenarios:
                1. All the proposed types are accepted, a type written by the user too
                2. A room is sent to another computer: it is the same room
                3. A mod adds its own room
    """

    def test_functional_types(self):
        room = Room(readOnly=False)

        for placeType in ROOM_TYPES + ["type d'un utilisateur"]:
            room.placeType = placeType
            assert room.have_type(placeType) == True
        assert len(set(ROOM_TYPES)) == len(ROOM_TYPES)

    def test_functional_sent_room(self):
        room = Room(placeName="cuisine", placeType="kitchen", roomFloor=2, placeLength=20, placeWidth=10.5)
        received = Room.__init_from_bytes__(room.to_bytes())

        assert received == room
        assert (received.roomId, received.placeSurface) == (room.roomId, 210.0)

    def test_functional_room_of_a_mod(self):
        room = PaintedTestRoomOfMod(placeName="cuisine", extraData={"color": "blue"})
        rebuilt = PaintedTestRoomOfMod.__init_from_dict__(room.to_dict())

        assert type(rebuilt) is PaintedTestRoomOfMod
        assert rebuilt.color == "blue"
