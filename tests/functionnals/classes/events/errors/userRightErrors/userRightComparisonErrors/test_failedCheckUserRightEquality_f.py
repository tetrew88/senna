"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightComparisonErrors.failedCheckUserRightEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckUserRightEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckUserRightEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckUserRightEquality
    target = UserRightTarget()
