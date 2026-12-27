"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComparisonErrors.failedCheckSystemDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSystemDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSystemDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSystemDiff
    target = SystemTarget()
