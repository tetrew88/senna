"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomSerializationEvents.roomSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomSerializationEvent
    target = RoomTarget()