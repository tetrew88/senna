"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomComparisonEvents.roomDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomDiffChecked
    target = RoomTarget()