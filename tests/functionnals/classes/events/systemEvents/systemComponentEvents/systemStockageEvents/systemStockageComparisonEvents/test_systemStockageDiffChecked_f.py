"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageComparisonEvents.systemStockageDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageDiffChecked
    target = SystemStockageTarget()
