"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemComparisonErrors.incompatibleOperatingSystemComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleOperatingSystemComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleOperatingSystemComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleOperatingSystemComparison
    target = OperatingSystemTarget()
