"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomAccessErrors.roomAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomAccessError
    target = RoomTarget()