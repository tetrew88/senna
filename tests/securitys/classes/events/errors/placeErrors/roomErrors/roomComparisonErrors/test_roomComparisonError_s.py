"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomComparisonErrors.roomComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomComparisonError
    target = RoomTarget()