"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userComparisonErrors.failedCheckUserDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckUserDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckUserDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckUserDiff
    target = UserTarget()
