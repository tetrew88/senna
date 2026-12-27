"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramComparisonErrors.incompatibleRamComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleRamComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleRamComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleRamComparison
    target = RamTarget()
