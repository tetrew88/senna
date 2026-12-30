"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomComparisonErrors.failedCheckRoomEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckRoomEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckRoomEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckRoomEquality
    target = RoomTarget()