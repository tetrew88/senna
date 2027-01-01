"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightComparisonErrors.failedCheckUserRightEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckUserRightEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckUserRightEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckUserRightEquality
    target = UserRightTarget()
