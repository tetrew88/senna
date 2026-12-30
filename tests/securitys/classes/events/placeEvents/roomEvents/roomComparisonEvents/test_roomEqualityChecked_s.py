"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomComparisonEvents.roomEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomEqualityChecked
    target = RoomTarget()