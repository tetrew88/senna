"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamLifeCycleEvent
    target = RamTarget()
