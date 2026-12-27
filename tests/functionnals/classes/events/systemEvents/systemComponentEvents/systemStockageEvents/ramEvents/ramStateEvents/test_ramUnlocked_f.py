"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamUnlocked
    target = RamTarget()
