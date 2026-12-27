"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramComparisonEvents.ramDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamDiffChecked
    target = RamTarget()
