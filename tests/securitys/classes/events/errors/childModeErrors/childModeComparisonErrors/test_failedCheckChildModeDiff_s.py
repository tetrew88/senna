"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeComparisonErrors.failedCheckChildModeDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckChildModeDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckChildModeDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckChildModeDiff
    target = ChildModeTarget()
