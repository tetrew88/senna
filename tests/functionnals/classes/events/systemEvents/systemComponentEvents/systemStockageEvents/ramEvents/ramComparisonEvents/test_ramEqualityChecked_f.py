"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramComparisonEvents.ramEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamEqualityChecked
    target = RamTarget()
