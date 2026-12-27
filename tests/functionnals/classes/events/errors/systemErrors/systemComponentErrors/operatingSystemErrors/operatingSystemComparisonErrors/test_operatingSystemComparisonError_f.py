"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemComparisonErrors.operatingSystemComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemComparisonError
    target = OperatingSystemTarget()
