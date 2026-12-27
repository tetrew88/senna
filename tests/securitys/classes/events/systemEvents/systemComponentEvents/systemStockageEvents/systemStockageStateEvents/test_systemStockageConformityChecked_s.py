"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageConformityChecked
    target = SystemStockageTarget()
