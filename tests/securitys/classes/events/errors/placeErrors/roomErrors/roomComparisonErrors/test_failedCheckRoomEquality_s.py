"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomComparisonErrors.failedCheckRoomEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckRoomEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckRoomEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckRoomEquality
    target = RoomTarget()