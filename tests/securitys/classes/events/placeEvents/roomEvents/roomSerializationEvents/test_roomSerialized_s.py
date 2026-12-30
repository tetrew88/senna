"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomSerializationEvents.roomSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomSerialized
    target = RoomTarget()