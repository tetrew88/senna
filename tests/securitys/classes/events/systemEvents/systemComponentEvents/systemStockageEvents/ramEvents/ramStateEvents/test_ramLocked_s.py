"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamLocked
    target = RamTarget()
