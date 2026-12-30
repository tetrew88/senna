"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStorageEvents.roomStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomStorageEvent
    target = RoomTarget()