"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamUnlocked
    target = RamTarget()
