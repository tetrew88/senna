"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamPriorityChanged
    target = RamTarget()
