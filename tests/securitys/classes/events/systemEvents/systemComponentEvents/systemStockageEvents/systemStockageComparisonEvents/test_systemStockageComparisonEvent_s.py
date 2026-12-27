"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageComparisonEvents.systemStockageComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageComparisonEvent
    target = SystemStockageTarget()
