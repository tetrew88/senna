"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.roomInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomInactiveError
    target = RoomTarget()