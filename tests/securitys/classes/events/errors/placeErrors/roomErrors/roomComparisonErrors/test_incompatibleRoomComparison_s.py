"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomComparisonErrors.incompatibleRoomComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleRoomComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleRoomComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleRoomComparison
    target = RoomTarget()