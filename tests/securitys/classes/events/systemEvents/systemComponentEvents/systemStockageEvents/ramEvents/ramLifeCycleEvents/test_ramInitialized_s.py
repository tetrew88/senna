"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamInitialized
    target = RamTarget()
