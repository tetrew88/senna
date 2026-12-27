"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageCloned
    target = SystemStockageTarget()
