"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamCloned
    target = RamTarget()
