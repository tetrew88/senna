"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationComparisonErrors.failedCheckApplicationEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckApplicationEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckApplicationEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckApplicationEquality
    target = ApplicationTarget()
