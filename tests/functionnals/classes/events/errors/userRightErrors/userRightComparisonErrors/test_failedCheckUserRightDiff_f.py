"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightComparisonErrors.failedCheckUserRightDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckUserRightDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckUserRightDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckUserRightDiff
    target = UserRightTarget()
