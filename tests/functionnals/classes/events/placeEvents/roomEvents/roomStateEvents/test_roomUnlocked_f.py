"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomUnlocked
    target = RoomTarget()