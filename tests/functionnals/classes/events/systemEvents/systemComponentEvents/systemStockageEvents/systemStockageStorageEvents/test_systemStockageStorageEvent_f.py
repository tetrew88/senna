"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageStorageEvent
    target = SystemStockageTarget()
