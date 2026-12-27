"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramComparisonEvents.ramDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamDiffChecked
    target = RamTarget()
