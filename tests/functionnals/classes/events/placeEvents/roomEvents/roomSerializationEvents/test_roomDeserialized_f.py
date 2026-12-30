"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomSerializationEvents.roomDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomDeserialized
    target = RoomTarget()