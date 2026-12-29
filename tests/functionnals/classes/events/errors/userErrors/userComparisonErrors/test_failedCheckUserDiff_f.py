"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userComparisonErrors.failedCheckUserDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckUserDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckUserDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckUserDiff
    target = UserTarget()
