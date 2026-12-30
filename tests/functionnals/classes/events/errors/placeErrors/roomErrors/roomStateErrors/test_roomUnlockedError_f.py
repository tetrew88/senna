"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.roomUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomUnlockedError
    target = RoomTarget()