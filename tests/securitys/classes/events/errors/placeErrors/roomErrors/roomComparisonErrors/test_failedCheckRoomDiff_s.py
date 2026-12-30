"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomComparisonErrors.failedCheckRoomDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckRoomDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckRoomDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckRoomDiff
    target = RoomTarget()