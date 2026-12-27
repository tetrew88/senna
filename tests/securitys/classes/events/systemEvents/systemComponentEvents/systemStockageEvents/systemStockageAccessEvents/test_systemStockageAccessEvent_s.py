"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageAccessEvents.systemStockageAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageAccessEvent
    target = SystemStockageTarget()
