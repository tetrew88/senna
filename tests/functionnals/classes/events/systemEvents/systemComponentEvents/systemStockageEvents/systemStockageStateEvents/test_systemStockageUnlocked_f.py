"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageUnlocked
    target = SystemStockageTarget()
