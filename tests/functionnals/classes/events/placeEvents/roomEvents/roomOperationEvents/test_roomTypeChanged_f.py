"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomOperationEvents.roomTypeChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomTypeChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomTypeChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomTypeChanged
    target = RoomTarget()