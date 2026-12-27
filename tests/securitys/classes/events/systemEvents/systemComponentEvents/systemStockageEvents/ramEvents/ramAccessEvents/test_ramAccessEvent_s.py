"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramAccessEvents.ramAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamAccessEvent
    target = RamTarget()
