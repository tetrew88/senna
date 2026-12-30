"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomAccessEvents.roomAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomAccessEvent
    target = RoomTarget()