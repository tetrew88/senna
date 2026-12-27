"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemComparisonErrors.operatingSystemComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemComparisonError
    target = OperatingSystemTarget()
