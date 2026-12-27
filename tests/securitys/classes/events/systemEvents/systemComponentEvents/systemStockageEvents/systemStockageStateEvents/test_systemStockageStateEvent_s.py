"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageStateEvent
    target = SystemStockageTarget()
