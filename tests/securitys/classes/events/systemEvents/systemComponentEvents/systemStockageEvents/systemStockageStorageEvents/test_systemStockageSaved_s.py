"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageSaved
    target = SystemStockageTarget()
