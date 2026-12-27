"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageLoaded
    target = SystemStockageTarget()
