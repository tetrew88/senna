"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemComparisonErrors.failedCheckOperatingSystemDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckOperatingSystemDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckOperatingSystemDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckOperatingSystemDiff
    target = OperatingSystemTarget()
