"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.roomUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomUnlockedError
    target = RoomTarget()