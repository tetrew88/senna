"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamStorageEvent
    target = RamTarget()
