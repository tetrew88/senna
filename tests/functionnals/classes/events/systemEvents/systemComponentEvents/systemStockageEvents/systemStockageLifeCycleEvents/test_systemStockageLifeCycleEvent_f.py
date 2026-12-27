"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageLifeCycleEvent
    target = SystemStockageTarget()
