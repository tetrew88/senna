"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userComparisonErrors.failedCheckUserEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckUserEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckUserEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckUserEquality
    target = UserTarget()
