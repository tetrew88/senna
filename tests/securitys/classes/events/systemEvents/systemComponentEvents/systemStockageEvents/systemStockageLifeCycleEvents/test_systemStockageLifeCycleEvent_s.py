"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageLifeCycleEvent
    target = SystemStockageTarget()
