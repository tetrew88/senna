"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageDisabled
    target = SystemStockageTarget()
