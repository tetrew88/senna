"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamPriorityChanged
    target = RamTarget()
