"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramComparisonErrors.incompatibleRamComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleRamComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleRamComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleRamComparison
    target = RamTarget()
