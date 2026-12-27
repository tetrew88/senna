"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageComparisonEvents.systemStockageComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageComparisonEvent
    target = SystemStockageTarget()
