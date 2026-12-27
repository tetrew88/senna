"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageStorageEvent
    target = SystemStockageTarget()
