"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageInitialized
    target = SystemStockageTarget()
