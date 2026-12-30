"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStorageEvents.roomUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomUnregistered
    target = RoomTarget()