"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomSerializationEvents.roomDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomDeserialized
    target = RoomTarget()