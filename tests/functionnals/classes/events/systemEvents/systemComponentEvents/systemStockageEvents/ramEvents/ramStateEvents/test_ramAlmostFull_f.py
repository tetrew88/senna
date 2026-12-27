"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramAlmostFull import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramAlmostFull_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamAlmostFull

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamAlmostFull
    target = RamTarget()
