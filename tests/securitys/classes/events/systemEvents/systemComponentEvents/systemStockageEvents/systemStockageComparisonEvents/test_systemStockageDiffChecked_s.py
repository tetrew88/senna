"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageComparisonEvents.systemStockageDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageDiffChecked
    target = SystemStockageTarget()
