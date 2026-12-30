"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomOperationEvents.roomFloorChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomFloorChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomFloorChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomFloorChanged
    target = RoomTarget()