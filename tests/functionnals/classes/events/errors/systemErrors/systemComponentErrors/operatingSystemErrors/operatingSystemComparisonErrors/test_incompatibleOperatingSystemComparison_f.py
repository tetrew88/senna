"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemComparisonErrors.incompatibleOperatingSystemComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleOperatingSystemComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleOperatingSystemComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleOperatingSystemComparison
    target = OperatingSystemTarget()
