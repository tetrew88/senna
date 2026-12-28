"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationComparisonErrors.failedCheckApplicationDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckApplicationDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckApplicationDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckApplicationDiff
    target = ApplicationTarget()
