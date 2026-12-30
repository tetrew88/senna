"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStorageEvents.roomSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomSaved
    target = RoomTarget()