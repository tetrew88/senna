"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemComparisonErrors.failedCheckOperatingSystemEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckOperatingSystemEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckOperatingSystemEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckOperatingSystemEquality
    target = OperatingSystemTarget()
