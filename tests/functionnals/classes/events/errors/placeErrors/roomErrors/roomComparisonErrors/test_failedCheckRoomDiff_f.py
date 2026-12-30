"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomComparisonErrors.failedCheckRoomDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckRoomDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckRoomDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckRoomDiff
    target = RoomTarget()