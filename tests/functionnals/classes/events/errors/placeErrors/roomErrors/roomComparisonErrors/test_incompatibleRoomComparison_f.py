"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomComparisonErrors.incompatibleRoomComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleRoomComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleRoomComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleRoomComparison
    target = RoomTarget()