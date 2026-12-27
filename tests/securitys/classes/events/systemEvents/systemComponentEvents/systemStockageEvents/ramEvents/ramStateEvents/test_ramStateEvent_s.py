"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamStateEvent
    target = RamTarget()
