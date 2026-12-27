"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageUnregistered
    target = SystemStockageTarget()
