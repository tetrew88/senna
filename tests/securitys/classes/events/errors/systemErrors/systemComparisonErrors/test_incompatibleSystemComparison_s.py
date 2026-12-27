"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComparisonErrors.incompatibleSystemComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleSystemComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleSystemComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleSystemComparison
    target = SystemTarget()
