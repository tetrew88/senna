"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageStateChanged
    target = SystemStockageTarget()
