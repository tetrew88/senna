"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamStateChanged
    target = RamTarget()
