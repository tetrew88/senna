"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeComparisonErrors.failedCheckChildModeEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckChildModeEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckChildModeEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckChildModeEquality
    target = ChildModeTarget()
