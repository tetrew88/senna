"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processComparisonErrors.incompatibleProcessComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleProcessComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleProcessComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleProcessComparison
    target = ProcessTarget()
