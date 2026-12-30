"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomComparisonEvents.roomEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomEqualityChecked
    target = RoomTarget()