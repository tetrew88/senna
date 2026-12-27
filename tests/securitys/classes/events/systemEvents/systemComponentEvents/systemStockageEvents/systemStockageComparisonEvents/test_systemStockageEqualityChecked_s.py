"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageComparisonEvents.systemStockageEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageEqualityChecked
    target = SystemStockageTarget()
