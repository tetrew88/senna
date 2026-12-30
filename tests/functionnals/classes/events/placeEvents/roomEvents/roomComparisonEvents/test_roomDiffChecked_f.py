"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomComparisonEvents.roomDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomDiffChecked
    target = RoomTarget()