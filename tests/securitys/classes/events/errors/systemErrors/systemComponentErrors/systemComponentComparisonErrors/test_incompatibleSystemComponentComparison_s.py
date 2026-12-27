"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentComparisonErrors.incompatibleSystemComponentComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleSystemComponentComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleSystemComponentComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleSystemComponentComparison
    target = SystemComponentTarget()
