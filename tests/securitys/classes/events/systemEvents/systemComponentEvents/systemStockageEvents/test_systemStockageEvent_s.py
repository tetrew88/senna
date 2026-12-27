"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageEvent
    target = SystemStockageTarget()
