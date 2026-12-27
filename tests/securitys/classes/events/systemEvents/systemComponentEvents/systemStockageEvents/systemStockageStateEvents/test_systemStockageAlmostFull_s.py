"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageAlmostFull import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageAlmostFull_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageAlmostFull

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageAlmostFull
    target = SystemStockageTarget()
