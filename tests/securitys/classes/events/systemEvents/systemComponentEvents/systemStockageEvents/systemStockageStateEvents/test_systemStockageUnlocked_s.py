"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageUnlocked
    target = SystemStockageTarget()
