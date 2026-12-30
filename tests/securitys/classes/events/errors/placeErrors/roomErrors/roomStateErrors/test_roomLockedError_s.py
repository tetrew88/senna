"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.roomLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomLockedError
    target = RoomTarget()