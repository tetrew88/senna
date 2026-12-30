"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomOperationEvents.roomDimensionsChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomDimensionsChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomDimensionsChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomDimensionsChanged
    target = RoomTarget()