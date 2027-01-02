"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeComparisonErrors.failedCheckChildModeEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckChildModeEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckChildModeEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckChildModeEquality
    target = ChildModeTarget()
