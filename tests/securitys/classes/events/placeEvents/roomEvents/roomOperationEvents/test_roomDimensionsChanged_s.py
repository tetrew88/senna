"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomOperationEvents.roomDimensionsChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomDimensionsChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomDimensionsChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomDimensionsChanged
    target = RoomTarget()