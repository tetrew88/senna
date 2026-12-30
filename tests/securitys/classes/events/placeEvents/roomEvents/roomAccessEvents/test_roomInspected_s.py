"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomAccessEvents.roomInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomInspected
    target = RoomTarget()