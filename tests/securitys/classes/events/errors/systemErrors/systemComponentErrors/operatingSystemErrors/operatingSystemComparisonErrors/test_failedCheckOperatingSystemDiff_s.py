"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemComparisonErrors.failedCheckOperatingSystemDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckOperatingSystemDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckOperatingSystemDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckOperatingSystemDiff
    target = OperatingSystemTarget()
