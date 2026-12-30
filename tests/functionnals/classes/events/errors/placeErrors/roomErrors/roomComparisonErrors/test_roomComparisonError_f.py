"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomComparisonErrors.roomComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomComparisonError
    target = RoomTarget()