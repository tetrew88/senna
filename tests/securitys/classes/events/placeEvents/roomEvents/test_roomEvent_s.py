"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomEvent
    target = RoomTarget()