"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStorageEvents.roomStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomStorageEvent
    target = RoomTarget()