"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomOperationEvents.roomFloorChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomFloorChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomFloorChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomFloorChanged
    target = RoomTarget()