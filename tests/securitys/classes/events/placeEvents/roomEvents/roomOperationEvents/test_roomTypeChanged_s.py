"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomOperationEvents.roomTypeChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomTypeChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomTypeChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomTypeChanged
    target = RoomTarget()