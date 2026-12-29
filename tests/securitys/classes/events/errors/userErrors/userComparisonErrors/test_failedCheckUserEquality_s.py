"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userComparisonErrors.failedCheckUserEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckUserEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckUserEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckUserEquality
    target = UserTarget()
