"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramComparisonEvents.ramComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamComparisonEvent
    target = RamTarget()
