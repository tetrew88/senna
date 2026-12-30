"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomComparisonEvents.roomComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomComparisonEvent
    target = RoomTarget()