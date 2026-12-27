"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamStorageEvent
    target = RamTarget()
