"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomLocked
    target = RoomTarget()