"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamLifeCycleEvent
    target = RamTarget()
