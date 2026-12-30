"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomUnlocked
    target = RoomTarget()