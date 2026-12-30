"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomSerializationEvents.roomSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomSerialized
    target = RoomTarget()