"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.failedCheckClassEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckClassEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckClassEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckClassEquality
    target = MainClassTarget()
