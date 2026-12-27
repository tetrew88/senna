"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramComparisonEvents.ramEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamEqualityChecked
    target = RamTarget()
