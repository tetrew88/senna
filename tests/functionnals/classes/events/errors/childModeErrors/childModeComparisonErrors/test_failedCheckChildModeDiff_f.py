"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeComparisonErrors.failedCheckChildModeDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckChildModeDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckChildModeDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckChildModeDiff
    target = ChildModeTarget()
