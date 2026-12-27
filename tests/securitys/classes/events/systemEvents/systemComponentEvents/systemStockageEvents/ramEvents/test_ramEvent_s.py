"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamEvent
    target = RamTarget()
