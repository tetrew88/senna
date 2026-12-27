"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageExpired
    target = SystemStockageTarget()
