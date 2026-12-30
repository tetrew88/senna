"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomSerializationEvents.roomSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomSerializationEvent
    target = RoomTarget()