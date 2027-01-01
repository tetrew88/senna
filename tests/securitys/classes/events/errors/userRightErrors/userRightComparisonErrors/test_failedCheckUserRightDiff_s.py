"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightComparisonErrors.failedCheckUserRightDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckUserRightDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckUserRightDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckUserRightDiff
    target = UserRightTarget()
