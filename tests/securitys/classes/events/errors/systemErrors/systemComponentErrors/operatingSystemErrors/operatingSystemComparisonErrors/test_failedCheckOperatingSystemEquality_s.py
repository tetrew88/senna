"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemComparisonErrors.failedCheckOperatingSystemEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckOperatingSystemEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckOperatingSystemEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckOperatingSystemEquality
    target = OperatingSystemTarget()
