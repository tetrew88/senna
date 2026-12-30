"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomAccessEvents.roomInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomInspected
    target = RoomTarget()