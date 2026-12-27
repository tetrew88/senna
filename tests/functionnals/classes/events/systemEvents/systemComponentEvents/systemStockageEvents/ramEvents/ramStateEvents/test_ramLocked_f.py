"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamLocked
    target = RamTarget()
