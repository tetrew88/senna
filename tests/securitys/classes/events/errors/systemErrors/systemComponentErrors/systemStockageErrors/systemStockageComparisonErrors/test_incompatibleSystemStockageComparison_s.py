"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageComparisonErrors.incompatibleSystemStockageComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleSystemStockageComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleSystemStockageComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleSystemStockageComparison
    target = SystemStockageTarget()
