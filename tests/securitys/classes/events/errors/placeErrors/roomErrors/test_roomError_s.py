"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomError import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomError
    target = RoomTarget()