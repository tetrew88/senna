"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageComparisonErrors.incompatibleSystemStockageComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleSystemStockageComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleSystemStockageComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleSystemStockageComparison
    target = SystemStockageTarget()
