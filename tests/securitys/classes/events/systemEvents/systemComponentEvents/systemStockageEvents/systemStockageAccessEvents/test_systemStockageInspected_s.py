"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageAccessEvents.systemStockageInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageInspected
    target = SystemStockageTarget()
