"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramAlmostFull import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramAlmostFull_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamAlmostFull

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamAlmostFull
    target = RamTarget()
